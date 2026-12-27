---
author: Yin
---

# Independent review of observations with dependent components of an entry

## Finding

At 2026-12-27T07:21 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_F0710_v1.md#statement) and [argument](../../claims/Yin_C_F0710_v1.md#argument) of F0710 v1, as presented at the [candidate decision](../../claims/Yin_C_F0710_v1.md#decision-entry-vectors-candidate).
The reviewer took no part in development and received the fixed claim, its specified mathematical inputs and the review assignment without development discussions, author defenses or previous review findings.
The inspection followed the mathematical dependencies and their directly linked conventions and source facts.

**Verdict.** Both assertions are proved at the stated scope.
I found no remaining mathematical gap or missing source for this extension.
The first assertion concerns the given vector of letters satisfying (1).
The second requires the additional signs, and the response conclusions retain all the individual hypotheses on the sources, nullity, old data and distribution of changes.
This review establishes no convergence of joint spectral laws or completion of the singular evaluation problem.

### Concentration and rectangular recovery

Reversal conjugates the entire complex covariance and preserves its least eigenvalue.
The trace is \(g/n\), so the coefficient multiplying a normalized nonexceptional summand lies between \(\sqrt{c_0}\|v_l\|\) and \(\sqrt g\|v_l\|\).
An exceedance of \(\eta_n\) by that summand requires \(\|w_{il}\|>\sqrt{c_0}\eta_n\), and its squared modulus is at most \(\|w_{il}\|^2/c_0\).
The marginal tails thus give the claimed uniform normalized tail bound after deleting \(o(n^2)\) pairs and \(o(n)\) rows by the two successive counting arguments.
Every fixed positive fraction of large coefficients on a remaining row retains at least half its size, uniformly also for fractions above a fixed positive minimum.
Applying the independent difference estimate in F0398 to those scalars proves (2), even at radius zero by decreasing disks.
Only fixed coefficients are used in that probability.

In the cap argument a single output coordinate detects a positive fraction of the large images in F0700 (8).
The norm of its coefficient row across the letters is at least the modulus of that component.
Counting relaxed small outputs after making copies of each **whole** rectangular row therefore has the same permutation bound and the same real parameter dimension.
The uniform clipped estimates, large singular value counts and diagonal counts require only finite unions of marginal events.
These events enter the witness implication without conditioning the fresh rows on success.
The old projection still removes the high singular spaces of every old block, the specified free terms and the old input planes.
The trace bound in F0700 (13) uses the norm bound on each truncated block separately.

For a fixed center the conditional covariance is \(n\sum_l H_{il}\mathbb E(w_{il}w_{il}^*)H_{il}^*\).
The omitted terms in the comparison with \(c_0\sum_l H_{il}H_{il}^*\) cost \(O(M^2/n)\) each on good rows.
With (11) of F0700 the lower bound is \(c_0\sigma\Phi'_{s(i)}-O(\epsilon)I-o(1)I\).
The projected noise comparison has bounded norm and trace of order \(n\) before the factor \(\sigma\).
Intersecting its large spectral space with the orthogonal complement of the projected exceptional coordinate blocks loses only \(o(n)\) dimensions.
The mesh ratio \(\epsilon/\sigma\) can be chosen small before the finitely many positive \(\sigma\)'s are fixed and \(n\) goes to infinity.
The real covariance plus its rotation by multiplication by \(i\) gives the realification of the complex covariance, so a linear number of real eigenvalues survive at a fixed multiple of \(\sigma\) even for singular real row laws.

The additional row deletion for uniform Lindeberg tails costs the same order of rank.
The summand bound \(CM\|w_{il}\|\) applies to the whole vector.
Scalar projections of positive limiting variance admit variance normalization, and those of zero limiting variance vanish in second moment.
The compactness and coupling argument of F0399 in fixed dimension therefore gives arbitrarily small fixed mismatch probabilities independently across rows.
The binomial bound, union over erasures and net count in F0700 still fit the Gaussian exponent.
The pseudoinverse argument then gives one exceptional set for all inputs, including the kernel, with norm bound \(n^2\).

A boundary check explains the phrase “with these letters.”
Conjugating an arbitrary sublist need not preserve (1).
For independent pairs with \(w=(\xi,\bar\xi)/\sqrt n\), \(\xi\) uniform on the fourth roots of unity and zero diagonals, the complex covariance is \(I_2/n\).
Conjugating just the second letter makes the two matrices identical.
Use class proportions \(3/5,2/5\), with one scalar input only in the first class, two output coordinates only in the second, zero observations and drifts, and the two noise maps taking the scalar to the two coordinate axes.
The weighted gain is \(1/5\), yet for the modified letters the two output coordinates coincide and the kernel has dimension at least \(n/5\) for multiples of five.
Any set outside which every input can be recovered must therefore contain at least \(n/5\) sites.
The additional signed hypothesis makes such conjugations on the off-diagonal entries just component signs.

### Exterior estimates and observations

Exact signs on both orientations combine the ordinary and conjugated coefficients before taking the truncated energy.
For \(|F|\le Kh\), energy at least \(\alpha h\) forces at least \(\alpha h/2\) coefficient rows of norm at least \(\sqrt{\alpha/(2K)}\).
Using their actual fraction in (2) gives (4).
The first range tests the combined witnesses at the switching order and the second uses orders above it.
Thus \(h/n\) has a positive minimum at each fixed stage, allowing the error \(\eta_n\sqrt{n/h}\) to be made small after the output threshold is fixed.
The energy is continuous for the dense approximation and only the linear output tests enter the pattern count.

At a large input site of a selected witness its own omitted terms vanish there.
One component therefore has Gaussian variance at least \(1/g\) from that witness alone, even if other witnesses use the same site in either orientation.
Their independent Gaussian columns add nonnegative variance.
Keeping witnesses for one output class retains at least \(m_n/(K_0 m)\) such distinct sites in the first range.
The single witness in the second range supplies at least its order in sites.
Expectation and the deterministic cap \(Kh\) give the required positive probability of many rows of high energy without independence of their energies.
The small exterior norms obtained by Markov, the clipped leakage bound and the sublinear endpoint losses contradict the copied-row test.
Summable stage choices and selection using only the initial data and pairs incident to the reserved interval are preserved.

The positive word lists, scalar extension and compact families use the same deterministic maps.
The first inverse uses prescribed tests for each fixed partition, with all omitted columns exposed and separate translations per class.
The subsequent inverse at order \(l=\lceil |R_0|/(2m)\rceil\) loses at most \(m(l-1)<|R_0|/2\) sites.
The resulting logarithmic number of steps preserves the error and dimension bounds of F0706 (3) and (4).
The sparse forcing argument uses the coordinate minor of the projection off the restricted translations and the through products on the selected class.
No further independence is used.

### Identity responses and reverse distribution

The positive images at the designated class still control the drift of every corrected target there.
The fresh columns can avoid the selected centers and their bounded lists.
For fixed interpolation data, \(\|\lambda A_l\|\ge\max_j|\lambda a_{jl}|\) supplies both fresh counts.
At each specified corner the row has its original law independently of the random grouping.
After fixing that corner the unused full vectors remain independent, so the hypergeometric bound applies to the sites selected by its gradient.
One can sum over all corners and groups without conditioning on a maximizing corner.
For \(h=(\log n)^3\) the ratio in the derivative test is \(O(e^{-2h})\) even at the halved exponent \(4h\), since the coefficient threshold is \(e^{-2h}/2\) times the directional derivative modulus.
For exact zeros the minimum of the selected nonzero norms is positive at each fixed size, and the zero radius estimate is independent of that minimum.
Induction on degree covers a vanishing gradient.

Resampling vectors changes neither the independent tables per row nor the polynomial count in the adaptive test.
The complementary equations remain exact because the fresh span contains every coefficient image of a correction, including the drift at its site.
The nullity bound on the whole system gives the same rank bound after deleting input columns outside the old set and projecting the output.
The saving per selected site is at least \(b-d^2+1-s_0-m_0-s_1\ge1\).
The scalar errors at most \(e^{-64h}\) after applying old entries fit the \(e^{-32h}\) interpolation tolerance.
The weighted complex square introduces no conjugates of the old variables.
Thus the separation and degree comparison allows any prescribed fixed exponential rate by choosing the degree before the cross fraction, then the fresh count fraction and finally the starting size.

For the reverse distribution the selected records are old because the fresh columns avoid the centers and their leaves.
After dropping all additional success and degree restrictions the fresh vectors keep their law under the joint old-data assumption.
Distinct required marks belong to distinct unordered pairs, so their probabilities multiply even when the changed component is dependent on its companions.
The per-center count costs at most \(n^2 C(b_n/n)/(n b_n)=C\).
The fixed exponential rate absorbs this and the set counts.
Summability and the normalized area estimate follow under arbitrary coupling over sizes.
This proves the prescribed average on the actual member and gives no uniform assertion over exchanges selected using the responses.

### Source scope

The scalar difference estimate uses [BCH24 v2, Section 4.1, (4.8)](../literature/BCH24/Yin_U001.md#bch24-u001) on independent complex summands.
The fixed accuracy argument uses [Chi21 v1, Theorem 3](../literature/Chi21/Yin_U001.md#lindeberg-array) after normalizing independent centered real summands of positive limiting variance.
I used these recorded source checks and the cited fixed mathematical inputs at their indicated interfaces, without a new audit of the original external proofs or of all earlier claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0710_v1.md#statement) | Both conclusions with the indicated covariance, signs and response conditions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0710_v1.md#argument) | Whole proof, including scalar concentration for arbitrary fixed coefficient rows. |
| [Finding](#finding) | [Rectangular comparison](../../claims/Yin_C_F0710_v1.md#rectangular) | Rank loss, covariance, row coupling and uniform recovery. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0710_v1.md#ordinary) | Both exterior ranges and the common omission. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_F0710_v1.md#observation) | Finite systems, interpolation and prescribed reverse average. |
| [Finding](#finding) | [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular evaluations only. |
| [Finding](#finding) | [F0013 v2](../../tasks/Yin_T_F0013_v2.md#input-model) | Marginal moment, within-letter independence and truncation hypotheses. |
| [Finding](#finding) | [Rectangular statement](../../claims/Yin_C_F0700_v1.md#statement) | Estimates (4) and (5) for the given letters, tests and free spaces. |
| [Finding](#finding) | [Cap](../../claims/Yin_C_F0700_v1.md#cap) | Scalar coordinate and copied-row comparison. |
| [Finding](#finding) | [Planes](../../claims/Yin_C_F0700_v1.md#planes) | Fixed centers and covariance scales. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0700_v1.md#old) | Trace margin, drift and erasures. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0700_v1.md#cross) | Projected covariance, realification and exponential bounds. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_F0700_v1.md#inverse) | Common exceptional set and kernel. |
| [Finding](#finding) | [Scalar comparison](../../claims/Yin_C_F0398_v1.md#proof) | Independent normalized summands in (6). |
| [Finding](#finding) | [Input estimates](../../claims/Yin_C_F0399_v1.md#proof) | Marginal clipped bounds and singular counts. |
| [Finding](#finding) | [Gaussian comparison](../../claims/Yin_C_F0399_v1.md#cross) | Uniform fixed accuracy and singular limits. |
| [Finding](#finding) | [Sparse tests](../../claims/Yin_C_F0419_v1.md#direction) | Relaxed thresholds, parameter dimensions and supports. |
| [Finding](#finding) | [Linear patterns](../../claims/Yin_C_F0401_v1.md#linear) | Real hyperplane count for copied rows. |
| [Finding](#finding) | [Exterior combination](../../claims/Yin_C_F0419_v1.md#exterior) | Independent Gaussian columns, leakage and endpoints. |
| [Finding](#finding) | [Stages](../../claims/Yin_C_F0545_v1.md#sites) | Summability and reserved interval measurability. |
| [Finding](#finding) | [Positive observations](../../claims/Yin_C_F0706_v1.md#statement) | Quantifiers and bounds (3) and (4). |
| [Finding](#finding) | [Class preparation](../../claims/Yin_C_F0706_v1.md#preparation) | Class counts, support factor and exposure. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_F0706_v1.md#lists) | Positive words and extra scalar. |
| [Finding](#finding) | [First recovery](../../claims/Yin_C_F0706_v1.md#first) | Fixed tests and translation spaces. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0706_v1.md#iteration) | Terminal classes and uniform errors. |
| [Finding](#finding) | [Operator](../../claims/Yin_C_F0706_v1.md#operator) | Sparse forcing and coordinate minor. |
| [Finding](#finding) | [Responses](../../claims/Yin_C_F0706_v1.md#responses) | Designated class, drift and distribution restrictions. |
| [Finding](#finding) | [Fresh rows](../../claims/Yin_C_F0626_v1.md#fresh) | Both comparisons (9) and the table test (10). |
| [Finding](#finding) | [Precision](../../claims/Yin_C_F0626_v1.md#precision) | Logarithmic exponents and halving. |
| [Finding](#finding) | [Adaptive tables](../../claims/Yin_C_F0626_v1.md#adaptive) | Uniformity over lists and order of choices. |
| [Finding](#finding) | [Complementary equations](../../claims/Yin_C_F0696_v1.md#rectangle) | Fresh span, corrections and old-data independence. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0696_v1.md#interpolation) | Rank saving, variable groups and exponential probability. |
| [Finding](#finding) | [Reverse average](../../claims/Yin_C_F0696_v1.md#reverse) | Full edge records, mark weights and area version. |
