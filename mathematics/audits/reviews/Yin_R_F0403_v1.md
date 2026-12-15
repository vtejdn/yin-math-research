---
author: Yin
---

# Intermediate singular values of strict Wigner pencils under averaged Lindeberg tails

<a id="finding"></a>
## Independent finding

At 2026-12-15T13:39 UTC I completed an independent check of the [statement](../../claims/Yin_C_F0399_v1.md#statement) and the [whole argument](../../claims/Yin_C_F0399_v1.md#proof) of the 2026-12-15 candidate, through reverse restoration and the parameter conclusion.
I was a separate Codex reviewer with no role in developing the argument.
I first inspected the candidate, Task scope and mathematical inputs without development discussion, proposer defenses or prior project-review conclusions.
After forming my findings I compared the relevant earlier checks of the [scalar estimates](Yin_R_F0402_v1.md#finding), [array comparison](Yin_R_F0401_v1.md#finding), [covariance groups](Yin_R_F0389_v10.md#strict-expansion), [fixed drift](Yin_R_F0389_v11.md#sitewise-drift) and [adjoint expansion](Yin_R_F0389_v12.md#combined-blocks-whole-proof).
I also checked the clarified variance normalization and the added references for the scalar limit and the finite convex representation.
I find the compression alternative and its probability and area assertions proved at the stated scope.
The result leaves the singular values of the compression and the lowest indices uncontrolled and does not settle the determinant or planar Tasks.

### The common physical space

Both orientations in each color have the same scalar second moments and tail bounds.
Inside a single row the edges are independent, and intersecting the good row sets for finitely many colors discards \(o(n)\) sites.
Applying the four triangular real and imaginary bounds with sufficiently small tolerances and summing over the fixed channel and color indices gives the asserted uniform leakage estimate.
The diagonal indicators are independent across sites and have mean sum \(o(n)\) by (D-trunc), so their exceptional count has exponentially small failure at the fixed positive fraction.

For each tested vector on a prescribed support, some color supplies at least \(\theta n/(20g)\) large entries for large \(n\).
The row bound (6) of F0398 at \(1/(3\sqrt g)\) therefore gives small-square probability \(O_g(c_g+\eta_n/\sqrt\theta)\) on the good exterior rows.
Those rows involve disjoint unordered edges.
The paired samples have at most \(8n\) bounding hyperplanes in \(2g|F|\) real variables, with a slight common contraction preserving closed-test patterns at equality.
The support and pattern entropy is \(O_g(n\theta\log(1/\theta))\), strictly below the sign exponent for small \(\theta\).
On the complement of a support containing the large diagonals, input energy at most \(c'm\) spoils at most \(n/4\) of the tested rows for small fixed \(c'\), by the leakage estimate and the diagonal norm bound.
This gives a positive lower bound proportional to \(m\) independently of \(\theta\).

At the first crossing, the disjoint sets \(J\) supply at least \(\lceil m/4\rceil\) sites whose stacked Gaussian vectors have covariance trace at least one.
The Laplace bound \(e^{3/4}/4<0.54\) holds even at rank one, since \(\prod_j(1+3a_j)\ge1+3\sum_j a_j\).
The success threshold \(m/10\) is at most \(0.4\) of that sample, so the expectation alone gives success probability at least \(0.06\).
The expected exterior energy is at most \(5cm\) since all earlier exteriors contain the final exterior.
This contradicts the support test for sufficiently small \(c\) and establishes (2) without independence between Gaussian site norms.

In F0397 the truncated doubled trees use opposite orientations, and replacing one variance at a time costs the averaged deficit.
This gives the single-color semicircle law with support in \([-2,2]\), including heterogeneous pseudovariances.
Changing one independent row group costs rank at most two, giving exponential concentration for a fixed bounded-variation cutoff between \(2\) and \(3\) in absolute value.
Allocating at most \(2\theta n/g\) high directions per color suffices for the dimension budget, and the old principal high counts follow by singular-value monotonicity.
Hermitian symmetry bounds both adjoints on the same omitted space.

### The rectangular test

The adjoint dimension argument applies since the joint adjoint kernel condition gives full total output.
In the monic irreducible case a failure of expansion would give a common invariant proper plane, and the two joint kernel conditions follow from irreducibility and the nonzero noise hypothesis.
For \(q=1\) only nonzero noise matters.

For \(q>1\), trace one and \(a<\eta_q\) force a tier \(1\le r<q\).
Eliminating affine dependences in the real space of Hermitian matrices leaves at most \(q^2+1\) groups in the average.
The raw sum dominates that average by positivity, with all exceptional sites kept in \(I\).
The cross-vector net changes the covariance by at most \(2\epsilon\) in norm and moving the plane costs at most \(\epsilon\).

The projected combined trace is at least
\[
 \kappa\bigl(|I|-q(\delta+4\tau)n-n/100\bigr).
\]
Indeed the initial \(r+1\) directions per old site exceed the removed rank by this many dimensions before multiplying by \(\kappa\).
Annihilating the old plane image expresses the projected drift through the noise with high left spaces removed.
The squared Hilbert--Schmidt norm of that expression is at most \(gK^2\) times the noise trace, proving (5) even if the extra direction came from drift.
Removal of the entire exceptional column image allows arbitrary input magnitude there.
The remaining old component outside \(E'\) has norm at most \(\sqrt{q\eta_{r+1}}+\epsilon\), and the projected old map has bounded norm.

The new rows use disjoint cross edges independent of the old square.
Their complex covariance is exactly \(\Phi(Q_v)\) at the stated scaling.
The trace and norm bounds give linearly many projected complex eigenvalues at fixed height before (4), hence at height comparable to \(\eta_r/H\) after it.
In real coordinates the covariance plus its quarter-turn conjugate has the complex eigenvalues doubled in multiplicity.
The sum inequality thus leaves a linear count above half that height for the actual real covariance, even on line-supported inputs.
Rotating the matching Gaussian gives (7) with an exponent independent of the tier and of \(H\).

For each good row the scalar Lindeberg tail in any fixed real direction is bounded by \(C L^2\) times the row sum of normalized second moments above \(b_n\) for large \(n\).
If a subsequential projected variance has positive limit, division by its standard deviation gives the exact unit-variance scalar theorem.
If the limit is zero, the second moment suffices.
The projections determine the limiting characteristic function on the whole real space.
This proves the asserted uniform fixed-accuracy comparison by subsequences and matching common masses in continuity cells, including singular Gaussian limits.
Independent row couplings for one fixed center suffice.
With failure probability per good row small enough, the probability of more than \(\tau n\) failures is at most \(e^{-n}\) by the binomial bound.
The deterministic bad rows and the leakage rows together with these failures fit into \(4\tau n\).
For each fixed erased set the projection depends only on the old square and fixed tests.
Taking the union over those sets avoids conditioning the Gaussian on the realized erasures.
After the small fixed site fractions are chosen, the group and net cost is \(O(n\log H/H)+O_H(1)\).
The ratios of the two error scales \(\sqrt{\eta_{r+1}}\) and \(\epsilon\) to \(\sqrt{\eta_r/H}\) tend to zero as \(H\) increases, before choosing \(a\) and taking \(n\) large for the fixed \(L\).

### Visibility and the restored channel

Flattening preserves the row norms and the corresponding row sums.
The positive lower bound on \(\sum B_j^*B_j\) and the residual give (9) with a constant independent of \(\theta\).
Iteration from \(m\) down to \(j_0<m\) costs at most \((em/(j_0+1))^{C_2}\), including \(j_0=0\).
For \(j_0\ge m\) monotonicity suffices.
The margin \(\gamma-4\alpha(1+C_2)>\gamma/2\) absorbs the dimension factor at the stated logarithmic threshold.
The small tail thus gives an injective projection on at least half of \(V\) with relative compressed residual bounded by \((e^{-t}+C e^{-2\alpha t})/(1-\sqrt2 e^{-2\alpha t})\).

Otherwise the site maximum outside the top \(m\) permits deleting \(\beta n\) further sites at cost at most \(s^2/4\).
The top eigenvalue in (10) is bounded below by \(q^{-1}\sum_j\|B_j^*a_0\|^2\).
For \(q=1\) the bound \(Cn e^{-2\gamma t}\) contradicts the remaining mass directly.
For \(q>1\) the Gaussian second-moment lower test has fixed positive probability, and the fourth moment sum is at most twice the maximum squared row norm times \(s^2\).
Markov bounds therefore leave one realization with all the required upper controls.
The total omissions are at most \((4\theta+\beta)n\).
Normalizing the whole vector by its retained norm gives minimum covariance at most \(C(n/d)e^{-\gamma t}\) and residual at most \(Ce^{-t+\gamma t/2}\).
The rectangular estimate applies with \(3L_\theta\), leaving \(C_1,\alpha\) independent of \(\theta\).

For the restored row a Gaussian scalar test works for arbitrary coefficient vectors since each test variance equals the squared coefficient norm.
Additional independent terms, including the copied entries, can be frozen.
The second moment bounds \(\mathbb E\|T_0\|_{\rm HS}^2\) by \(\sum_j\|B_j\|_{\rm HS}^2\).
For fixed groups successive squaring by Cauchy--Schwarz gives the box lower bound \(p^{2^q}\).
Multilinearity cancels terms missing any group, leaving each permutation of the difference maps once, up to a common sign.

With the first \(r-1\) maps fixed their ranges span at most \(q(r-1)\) dimensions in \(\operatorname{ran}Q\).
In the exterior component with one factor outside this span only the new map can supply that factor.
Contracting the old factors against a unit linear functional attaining the previous maximum gives a channel vector determined before the next group, with coefficient of modulus \(H_{r-1}\) at the added input.
Thus cancellation among other terms cannot reduce that vector's norm below \(H_{r-1}\).
At least \(3\beta n/4\) eligible sites remain, so the hypergeometric mean is of order \(n\) and variance \(O(n)\).
One color covers a positive fraction of the sampled eligible sites, and the row estimate applies conditionally.
The induction starts also for \(q=1\) with the empty exterior product.
Taking \(v\) small and then \(n\) large makes failure less than \((p_0/2)^{2^q}\), contradicting the box event if \(p\ge p_0/2\) and \(2^qK_0^{q-1}u<(vb)^q\).

### Reverse restoration and scope

Failure of the exponential bound gives \(\log(eq n/d)<t/C+\log(2eq/C)\) for \(d\ge k/2\).
Failure of the compression bound then forces visibility on every such subspace on both sides.
The right restrictions cost at most \(qd_0+q^2\le k/2\) eventually, and zeroing all selected sites makes restriction isometric.
Projection to the principal right low space preserves orthogonality to \(F\) and costs at most \(e^{-t/2}\), giving (11).
The previous left sites vanish, so the current channel of norm at least \(c b_t\) gives (13) by dividing the two residual terms by that norm.
The ratio in (12) is \(O(e^{-t(1/2-(q+1)\gamma)})\).

For each fixed list the next principal projection is known before either orientation of its incident edges is exposed.
Condition (11) is Borel by finite-dimensional compactness on each projection rank, and the only other test is the restored row bound.
No selection of original low spaces or common compression enters the conditioning.
The count ratio is at most \((2p_0/\beta)^{d_0}\), giving more than the claimed polynomial margin after summing dyadic levels.
Countable rational witness tests and range projections make the same physical space measurable across all the stated compact sets.
Integrating the uniform single-tuple exceptions over finite area gives a summable expectation for every coupling.
This yields almost surely vanishing exceptional area without a simultaneous probability bound over all coefficients.

### Source scope

I accept the row concentration input at [Bai, Cui and Hu, arXiv v2, §4.1, (4.8)](../literature/BCH24/Yin_U001.md#bch24-u001) for independent summands and checked the adaptations of §§4.2–4.3 through F0398.
The scalar Gaussian comparison uses [Chi21, arXiv v1, §3, Theorem 3, pp. 4–6](../literature/Chi21/Yin_U001.md#lindeberg-array) at the unit-variance normalization checked above.
I used the recorded source inspections at these scopes without a fresh audit of the original papers.
The finite convex step follows directly by affine elimination in [F0385 v10](../../claims/Yin_C_F0385_v10.md#tiers).
The earlier fixed-law rectangular theorem supplies context only.
I found no unresolved source dependency for this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0399_v1.md#statement) | Strict compact families, physical dimension, thresholds, single-tuple probability and exceptional areas. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0399_v1.md#proof) | Whole proof including the three input bounds, common exceptional set and high directions. |
| [Finding](#finding) | [Rectangular test](../../claims/Yin_C_F0399_v1.md#flat) | Exceptional inputs, covariance groups, old rank and drift trace. |
| [Finding](#finding) | [Cross comparison](../../claims/Yin_C_F0399_v1.md#cross) | Real covariance, uniform couplings, erasures, nets and choice of constants. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0399_v1.md#visibility) | Both adjoints, compression iteration, retained mass and Gaussian selection. |
| [Finding](#finding) | [Exterior power](../../claims/Yin_C_F0399_v1.md#exterior) | Small-ball estimate, box lower bound and mixed exterior induction. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0399_v1.md#deletion) | Restricted spaces, principal residuals, conditional probability, list count and measurability. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, reflection, centering and unit off-diagonal variance, (L-off) and (D-trunc). |
| [Finding](#finding) | [Scalar rows](../../claims/Yin_C_F0398_v1.md#proof) | Good rows, scalar concentration and independent Gaussian testing in (6)–(7). |
| [Finding](#finding) | [Scalar exceptional set](../../claims/Yin_C_F0398_v1.md#spread) | Triangles, swaps, hyperplanes, exterior energy and simultaneous witnesses. |
| [Finding](#finding) | [Scalar iteration](../../claims/Yin_C_F0398_v1.md#compression) | Tail recursion and projection onto the fixed space. |
| [Finding](#finding) | [Scalar deletion](../../claims/Yin_C_F0398_v1.md#deletion) | Two orientations, reverse restoration and expected list count. |
| [Finding](#finding) | [Array comparison](../../claims/Yin_C_F0397_v1.md#weak) | Single-color semicircle law and bounded-test concentration. |
| [Finding](#finding) | [Row concentration](../../claims/Yin_C_F0186_v4.md#row-concentration) | Rank two per independent upper row for one Hermitian input. |
| [Finding](#finding) | [Adjoints](../../claims/Yin_C_F0385_v12.md#low) | Dual expansion and joint noise kernels. |
| [Finding](#finding) | [Earlier rectangular theorem](../../claims/Yin_C_F0385_v11.md#statement) | Compared fixed-law scope only. |
| [Finding](#finding) | [Covariance groups](../../claims/Yin_C_F0385_v11.md#branches) | Positive group sum and change of exceptional-site assignment. |
| [Finding](#finding) | [Cell selection](../../claims/Yin_C_F0385_v10.md#tiers) | Affine elimination in the Hermitian matrix space. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | Recorded scalar inequality (4.8) and mechanisms in §§4.1–4.3. |
| [Finding](#finding) | [Chi21](../literature/Chi21/Yin_U001.md#lindeberg-array) | Scalar triangular-array theorem on normalized real projections. |
