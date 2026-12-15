---
author: Yin
---

# One singular value per block and three conditions for Brown convergence in probability

## Finding

At 2026-12-15T15:19 UTC I independently checked the whole [second version](../../claims/Yin_C_F0406_v2.md#statement) for Yin, including its hypotheses, probability quantifiers, proof and applications of the fixed inputs below.
I was a separate reviewing agent outside proof development.
I formed my findings from the candidate, the relevant [Task contract](../../tasks/Yin_T_F0012_v4.md#contract), rules and mathematical inputs before checking the inputs' selected assessments.
I received no development discussion, defenses or previous review conclusions for this argument.
I checked the added attribution for skew pairing after identifying that source omission.
The proof itself was unchanged.

**Mathematical finding.**
The argument establishes both statements at the indicated probability and mean scopes.
The unrestricted reduction concerns a random level and leaves the smallest singular value in each nonconstant block.
The output test is an equivalence, whereas the separate block tests suffice.
The three conditions each remove the remaining value within their stated domains.
This review does not establish almost-sure convergence, necessity of those conditions, exact finite invertibility for a general free denominator or completion of the exploratory Task.

### Selection and the second singular value

The [array model](../../tasks/Yin_T_F0013_v2.md#input-model) gives independence within each size after the simultaneous permutation and diagonal unitary conjugation.
The moduli, variances and diagonal test are preserved.
The bounded averages in (D-trunc) tend to zero in expectation because they are bounded by a constant times the diagonal log averages and tend to zero in probability.
On each further subsequence with the diagonal log limit almost surely, the old compression estimates apply with the original determinant scaling.
Multiplying the old and fresh entries by \(\sqrt{N/n}\) and the corresponding coefficients by \(\sqrt{n/N}\) gives off-diagonal variance \(1/n\) and preserves both joint kernel bounds.
Finitely many deleted sites preserve all the required exceptional fractions.
The active sets give a finite partition, and exclusions of small positive coefficient norms or small nonzero intertwiner singular values can be undone by countable exhaustion.
The transpose tuple is irreducible by taking annihilators, so a nonzero intertwiner has trivial kernel and full image.

If the bad event has probability at least \(p>0\), its conditional probability is at least \(p/2\) on frozen data of probability at least \(p/2\).
The new internal block uses no edge from a new site to an old one.
The joint spread tests for the old matrix and its adjoint can be imposed with summable failure budgets of total less than \(p/4\) by first choosing the compression fractions for each test.
For any finite initial list the remaining norm and log bounds cost \(o(1)\) at fixed tolerance.
Increasing the list length slowly and decreasing the tolerances gives deterministic data with the same positive conditional lower bound.
Smaller rational residual exponents and exceptional fractions imply the required real tests.
This selection also permits the additional tests in the inequivalent case before choosing a gap exponent.

The earlier bound starting at \(q+1\) applies on a prefix by placing the required earlier good sites inside it.
After taking limits of the first \(q+1\) normalized negative logs, the number \(k\) of positive limits, including infinite ones, is at most \(q\).
The next value gives the required subexponential inverse bound.
Thus \(r=q\ge\max(1,k-1)\) pairs exclude failure at \(s_2\).
For \(q>1\) the indices \(2,\ldots,q\) cost at most \((q-1)\log^-s_2\), and for \(q=1\) the old list already starts at two.
This works on any fixed earlier prefix, so a fresh selection with one pair leaves \(k\le1\).
The zero case is excluded by the first-value conclusion of the pair result.

### A single color

At \(k=1\) the first \(q\) probes have a \(Q\)-basis of inverse norm at most \(e^{an}\) with positive probability uniformly along the frozen sequence for every sufficiently small fixed \(a>0\).
Conditional on this event the graph map \(A\) has norm \(O(e^{an})\).
For a maximizing unit vector \(x\) of the indicated \(B_j\), adjoint spread tested against \(B_jx/\|B_jx\|\) yields \(\|B_j^{\mathsf T}\bar W_i\|\ge c_1e^{-an}\) at a positive fraction of positions even after the \(o(n)\) exclusions.
The truncated moment \(\mathbb E|\Delta|^2\mathbf1_{\{1/n\le|\Delta|\le2\eta_n\}}\) is \((2+o(1))/n\), and the weighted direction has \(|\mathbb E\theta^2|\le1-c/2\).
The resulting lower bound on the conditional mean square of the graph error and its pointwise upper bound are fixed multiples of the same \(\|u\|^2+\|v\|^2\).
Hence the independent extra probe has distance at least a fixed multiple of \(e^{-2an}\) from the graph with positive probability, uniformly in the earlier choices.
Projection to \(Q\) bounds the first volume below by \(e^{-qan}\).
Bounded column norms turn the resulting volume into a least singular lower bound of order \(e^{-(q+2)an}\).
Choosing \((q+2)a\) below the exponent in the necessary probe condition contradicts it without requiring \(B_j\) to be invertible.

### Rectangular estimate for the two actual pencils

With the exterior vector divided by \(\sqrt2\), the covariance has trace one and each diagonal part has trace \(1/2\).
At a gap after \(l\) eigenvalues, the bound by \(\pi_V+\lambda_{l+1}^{\downarrow}I\) gives both projection traces at least \(1/4\) when \(q\lambda_{l+1}^{\downarrow}<1/4\).
An invariant plane with both projections nonzero projects onto each irreducible summand.
A nonzero intersection contains the corresponding whole summand and hence forces the whole space.
Zero intersections would give an invertible intertwiner.
Compactness therefore gives the required uniform expansion on the indicated planes, including the net centers chosen there.

For \(d=2q\), the old projection removes at most
\[
             l|I|+d(2\delta+4\tau)n+2n/100
\]
dimensions with the row tolerance \(\tau\) of the cross estimate.
The two fixed rank allowances cover the high input spaces and the transpose errors.
Indeed the squared off-diagonal error divided by \(n\) tends to zero in probability by (3), and only \(o_{\mathbb P}(n)\) diagonal entries exceed any fixed cutoff.
Splitting at half the singular threshold and compressing gives the count simultaneously for all old sets.
Since \(|I|\ge n-((2q)^2+1)\lceil n/H_0\rceil\), expansion leaves a trace of order \(n\) for drift plus noise.
The old projection kills the **actual** image of the net plane and the actual columns on \(F\), so unbounded coordinates on \(F\) never multiply the modeling error.
The remaining difference has operator norm \(O(\xi)\) and squared Hilbert--Schmidt norm \(O(n\xi^2)\).
The projected drift estimate with input cutoff three therefore leaves a positive noise trace of order \(n\) for sufficiently small fixed \(\xi\).

At a fixed cross center the two summands use the same edge, while distinct old rows use disjoint edges.
Centering and the cap give the displayed error bound in the candidate with factor \(L^2\).
Its average over rows is \(o(1)\) for fixed \(L\), so outside a deterministic \(o(n)\) rows the complex covariance differs by \(o(1)\) in operator norm, also for the block diagonal covariance compressed by the projection.
This preserves the linear eigenvalue count at each fixed tier and \(H_0\).
Adding the real covariance to its rotation by \(i\) recovers the realification of the complex covariance and gives a linear eigenvalue count for the actual real comparison.
The joint summands have norm at most \(C L |W_{j,il}|\), so the scalar Lindeberg tests work also for dependent real and imaginary parts, with zero limiting variances handled by second moments.

For each fixed old input, sets, erased rows and centers, the Gaussian lower tail is exponential with constants independent of \(L\).
One can take the union over erased rows without conditioning the Gaussian on a successful coupling.
The common high-space and clipped-row failures are discarded only once.
The rank and entropy choices leave room for the extra \(o(n)\) rows, and the net costs \(O(n\log H_0/H_0)+O_{H_0}(1)\) fit after the erasure fractions and mesh constants are fixed.
The dependence on \(L\) enters only in how large \(n\) must be.
This proves the exclusion with the stated uniformity for each deterministic tuple, sufficient for integration in the independent level.

### Two masses and the probe covariance

Two successive Markov bounds in (3) give two good rows with the required uniform rescaled error off \(o(n)\) sites.
For each sufficiently small positive rational \(a\) the no-source mass estimate applies on both sides with the same physical \(S_\theta\).
Choose \(\theta\) small enough for the compression probability budget and \(|F|\le\delta n\), then use the rectangular test at its fixed resulting cap.
For \(a\) below a third of the gap exponent both exterior norms \(r_1,r_2\) are at least \(e^{-an/3}\), and the residual after division is at most \(\sqrt2 e^{-5an/3}\).
The exceptional-set inequality applies to the concatenation using \(B_jY_i/r_1\) and \(B_j^*W_i/r_2\) with the original Hermitian inputs.
Conjugating the second equation then supplies the transpose residual.
The exterior energy bound and two joint kernel margins give a common \(l\in H\) of squared norm \(O(1/|H|)\).
The product of the two positive swap ratios is at least one by minimality and at most \(\exp(\|u_l\|^2-\|u_i\|^2)\).
This gives the cap and hence the positive lower covariance on \(F^c\).

In the weighted law, the numerator for \(\mathbb E|\bar\theta-\sigma_j\theta|^2\) is bounded by twice the fresh centered error moment and the denominator is \((2+o(1))/n\).
For the normalized columns the model maps send \((x,y)\) to \((\sigma_jB_j^{\mathsf T}y,B_jx)\).
Their products with their adjoints sum to the direct sum of \(\overline{\sum_j B_j^*B_j}\) and \(\sum_j B_jB_j^*\), both uniformly positive.
The cap makes the additional \(o(n)\) exceptional positions outside \(F\) cost \(o(1)\) in the covariance sum, and the direction error contributes \(o(1/n)\) to the probe moment.
Thus every unit direction sees a fixed positive probability of a projection of order \(n^{-1/2}\) on retained sites.
Successive perpendicular tests on \(2q\) independent probes give a least singular bound of that order by the volume and norm bounds.
Restriction to the first \(q+1\) columns preserves it, and undoing the scaling costs at most \(e^{an/3}\) in the inverse bound.
Taking \(a\) sufficiently small contradicts the probe condition.

### Exact signs

For the equivalent tuples, transposition preserves the intertwiner equations and irreducibility makes the solution line unique.
Projection onto that kernel gives the stated measurable normalization, with inverse bounds by exhaustion.
The transformed coefficient satisfies \((SB_j)^{\mathsf T}=\lambda\sigma_j SB_j\), making the whole old and new matrices of sign \(\lambda\).
Bounded invertibility preserves the gap and positive failure probability up to a smaller exponent.
For the negative sign \(q\) is even.
The square of \(v\mapsto\overline{Av}\) is \(-A^*A\), so on each positive eigenspace the determinant of this square is simultaneously positive and \((-\lambda_0)^{\dim E_{\lambda_0}}\) for eigenvalue \(\lambda_0>0\).
The positive multiplicities and the nullity are even, excluding the single exceptional value.

For the positive sign the transformed joint margins follow from the bounds on \(S,S^{-1}\).
For the adjoint spread test write \((S^*\otimes I)Z=Z_0H\) in channel order with \(Z_0\) isometric and \(H,H^{-1}\) bounded.
The old residual outside the same source sites is at most a constant times the tested one, and expressing \(Z\) in terms of \(Z_0\) changes the test functional by a uniformly invertible map.
Half the requested exponent absorbs the constants, also on the direct side.
The pair proof only requires these tests and the deterministic old hypotheses.

Simplicity gives \(W'=\omega\bar Y'\) with a common unit scalar, allowing this choice also at zero.
Transposition preserves the inverse cut at the gap, and the actual directions give \(C=R^{\mathsf T}\).
Thus \(Q=\omega P^{\mathsf T}\) and the ordered returns are transposes.
Adjoining \(\omega,\omega^{-1}\) preserves these identities in the field of the pair proof.
The repeated bases and the arbitrarily long return tests give the separate surjections even after the indicated finite restrictions.
At \(t=k=1\) the distinct-label determinant identity forces the scalar Schur complement to vanish for freely chosen observations and invertible matched returns.
Substitution of the two graph maps \(\omega I\) forces \(U_{ba}=-U_{ab}^{\mathsf T}\), in conflict with the actual plus sign and the existence of an invertible return in characteristic zero.

### Output and sources

The integral of the first log divided by \(N\) controls its joint tail by Markov in the level with the bound capped at one.
Conversely joint convergence makes the exceptional area tend to zero in probability, and Cauchy--Schwarz with the tight disk \(L^2\) bound controls its contribution.
The same argument on compact coefficient sets treats the initial block lists.
The fixed output list lies between its first term and \(K_b\) times that term.
For the sufficient direction the triangular path comparison sums the diagonal losses from index one, and the affine positive logs and discarded areas are covered by the earlier estimates.
The weak and potential limits therefore follow in probability, and bounded weak tests pass to means.
The extra raw diagonal moment hypothesis supplies uniform integrability for every finite positive power of the potential error and expected tails at exponent \(2/k\), including the test endpoint.
For regularization the fixed \(1/j\) conclusions give the finite lists of expectation tolerances needed to choose increasing \(N_j\).
The [free limits](../../claims/Yin_C_F0394_v3.md#tikhonov) and higher integer log powers then give the asserted modes for each deterministic divergent \(j(N)\le J(N)\).
There is no summability or simultaneous pathwise conclusion in this selection.

**Source finding.**
The checked [Youla passage](../literature/You61/Yin_U001.md#skew-congruence) identifies the classical pairing at precisely the complex transpose-skew scope, with the argument supplied in the candidate.
The existing [scalar Lindeberg statement](../literature/Chi21/Yin_U001.md#lindeberg-array) applies to the standardized real projections, and the [matching-rank theorem](../literature/MNV16/Yin_U001.md#matching-rank) used by the pair argument applies after projection to real coefficients and rescaling the independent sign polynomial at fixed degree.
I found no unresolved source issue for the new reasoning.
I checked the indicated interfaces of the proved project inputs and used the recorded external statements at their inspected scopes, without a new audit of the external proofs or the whole earlier research chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_F0406_v2.md#statement) | Random-level and integrated lists, block sufficiency and output equivalence. |
| [Finding](#finding) | [Sufficient conditions](../../claims/Yin_C_F0406_v2.md#classes) | All three classes, allowed gauges and subsequences, probability and mean modes, slow regularization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0406_v2.md#pair) | Entire proof through the output transfer, including prefix selection, the second value and reduction to one old exception. |
| [Finding](#finding) | [One color](../../claims/Yin_C_F0406_v2.md#one-color) | Conditional graph distance, volume and choice of exponent. |
| [Finding](#finding) | [Joint estimate](../../claims/Yin_C_F0406_v2.md#joint) | Expansion, actual old image, transpose error, row comparison and uniformity of the cap constants. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0406_v2.md#normalize) | Common erasure, product minimization, probe covariance and singular lower bound. |
| [Finding](#finding) | [Exact signs](../../claims/Yin_C_F0406_v2.md#exact) | Transformed gaps and spread, parity, symmetry, field identities and rank contradiction. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_F0406_v2.md#limits) | Block-to-output implication, moment assumptions and deterministic schedules. |
| [Finding](#finding) | [R1 criterion](../../claims/Yin_C_F0406_v1.md#statement) | Model, fixed-index block tail and constant-length output test. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_F0406_v1.md#star) | Good-row condition and exact scope of the expectation and regularization conclusions. |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_F0406_v1.md#prefix) | Original determinant normalization, norm and compressed log estimates. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0406_v1.md#selection) | Available sites, countably many frozen tests and fixed earlier prefixes. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0406_v1.md#limits) | Path comparison, weak and potential limits, expectation and regularization selection. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_F0394_v4.md#compression) | Composition flag, compact exhaustion, disk and compression bounds. |
| [Finding](#finding) | [Input estimates](../../claims/Yin_C_F0399_v1.md#proof) | Common exceptional sets, clipping and high spaces. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0399_v1.md#flat) | Covariance gaps, group selection, drift and rank bounds. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0399_v1.md#cross) | Independent rows, true real covariance, coupling and union bounds. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_F0404_v1.md#statement) | Quantified tests with exceptional lists for the old matrix and its adjoint. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0404_v1.md#flat) | Marginal trace restriction and erasure of output rows. |
| [Finding](#finding) | [Retained mass](../../claims/Yin_C_F0404_v1.md#forcing) | Empty source case on the common physical compression. |
| [Finding](#finding) | [Site cap](../../claims/Yin_C_F0404_v1.md#choice) | Stacked columns and swap argument applied to the two masses. |
| [Finding](#finding) | [Old hypotheses](../../claims/Yin_C_F0405_v1.md#statement) | Singular gap, spread, joint margins and cutoff normalization. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0405_v1.md#signs) | Difference weighting, truncation and pseudovariance. |
| [Finding](#finding) | [Pair theorem](../../claims/Yin_C_F0407_v1.md#statement) | Pair counts, zero exceptional values and necessary probe condition at one exception. |
| [Finding](#finding) | [Experiment](../../claims/Yin_C_F0407_v1.md#experiment) | Deterministic transformed system and small leading coefficients under failure. |
| [Finding](#finding) | [Witnesses](../../claims/Yin_C_F0407_v1.md#witnesses) | Basis probabilities, observation order and ordered returns. |
| [Finding](#finding) | [Field](../../claims/Yin_C_F0407_v1.md#field) | Unit scalar, polynomial identities and surviving surjections. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_F0407_v1.md#polarization) | Independent choices in the one-pair determinant identity. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0407_v1.md#rank) | Schur complement, graph maps and transpose sign at rank one. |
| [Finding](#finding) | [Forms](../../claims/Yin_C_F0385_v14.md#forms) | Specialization to a monic tuple and its signed transpose. |
| [Finding](#finding) | [Skew pairing](../literature/You61/Yin_U001.md#skew-congruence) | Attribution for the even multiplicities, including nullity in even dimension. |
