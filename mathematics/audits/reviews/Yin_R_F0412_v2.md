---
author: Yin
---

# Independent review of site relations for strictly expanding pencils with arbitrary drift

<a id="finding"></a>
## Independent finding

At 2026-12-15T18:39 UTC I found the [site test](../../claims/Yin_C_F0408_v2.md#statement) proved, including the uniform comparison (3) and the full implication from (1) to (2).
I reviewed the 2026-12-15T18:37 candidate as a separate Codex agent with no role in proof development.
I formed my findings from the candidate, Task and necessary mathematical inputs before consulting [the monic review](Yin_R_F0412_v1.md#finding) on the unchanged estimates and [the coefficient review](Yin_R_F0428_v1.md#finding) on the pairs and phases.
I received no development dialogue or proposer defenses.
I checked the parts of the coefficient criterion used here directly, independently of the assessment of its other assertions.

The constants \(\delta,\gamma\) precede the choice of the fixed cap \(L\).
For each such cap the event allows the witnesses \(F,t,u,v\) to depend on the observations.
For a given sequence of arrays the failure bound is uniform over separate prior choices of coefficients and site families with the prescribed bounds.
The threshold size can depend on the cap and the array tails.
This necessary condition in probability for approximate kernels leaves the [F0012 convergence questions](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) open at their own scope.

### Comparison for two lists

Write \(U=B_jT_l\) and \(V=H_i B_j^{\mathsf T}\) on the oriented edge \(il\).
For \(w=\sqrt n(X_j)_{il}\) the expected squared Hilbert–Schmidt norm of \(wU-\bar wV\) is
\(\|U-\bar\rho_{il,j}V\|_{\rm HS}^2+(1-|\rho_{il,j}|^2)\|V\|_{\rm HS}^2\).
Independent centered colors eliminate the mixed terms.
The edge scaling and the outer normalization each supply one factor \(1/n\).

Grouping both orientations makes the retained summands independent at fixed lists.
The discarded bound divided by \(n\) has expectation \(o(1)\) simultaneously for all lists, since on a discarded edge its largest squared modulus is bounded by the sum of the squared moduli above \(\eta\).
The retained variables lie in \([0,b]\) with \(b=C'\eta^2\) and have total mean at most \(Cn\).
The displayed exponential inequality in the proof gives the two tail exponents at most \((-us+Cu^2)n/b\).
One may fix \(u\) with \(Cu<s/2\), then make \(b\) small enough for the union bound over both nets.
Indeed the bounded part in the input decomposition and its \(o(\sqrt n)\) remainder give a fixed Lipschitz bound with probability tending to one, so the mesh for tolerance \(s\) is independent of \(b\).
The expectation has the corresponding bound by the second moments.
This proves (3) even for two lists fitted jointly to the observations.

### Projection and conditioning

For \(q>1\) a common noise kernel line would have image span of dimension at most one under the full tuple.
Applying strict expansion also to the adjoint excludes the other joint kernel, and for \(q=1\) an active color suffices.
Compactness gives uniform margins.
Thus the two marginals dominate \(\kappa\sum_j B_jB_j^*\) and \(\kappa(\sum_j B_j^*B_j)^{\mathsf T}\) respectively, including the auxiliary term on the diagonal.
The Schur complement gives the graph bound even for singular joint covariance.

For sampling fraction \(s\) the expected sum of covariance discrepancies is \(O(L\sqrt n)\), using \(\sum_l\|x_l\|^4\le 2qL^2/n\).
The size restriction leaves a choice with discrepancy \(o(n)\).
The sampled trace is independent of the row and controls \(\|x|_J\|^2\), giving \(\|x|_J\|^2=O(s)\) for large \(n\).
Replacing the cross vector by a center within \(\eta'\le s\) costs \(O(\eta')\) per row in covariance.
Failure of the trace bound in (4) therefore forces a center trace at least \(asn/2\) for \(\eta'\) sufficiently small relative to \(as\).

For fixed sets, erasures and centers, the projection uses only principal data over \(I=J^c\).
The graph image costs at most \(q|I|\) dimensions, even if the drift is singular.
The entire images of the exceptional columns are removed, so arbitrarily large values on \(F\) have no effect.
Removing the high left singular spaces and large diagonal coordinates costs \(o(n)\) on the common input events and leaves bounded projected norm because \(D\) is bounded.
The remaining old part therefore costs \(O(\gamma+\eta')\).
The zero-diagonal spectral truncation used here follows by bounding the mass on \((3,K]\) by \(K^2\) times the vanishing singular fraction, then using the mean second-power tail above \(K\).

The cross rectangle has no drift, and its rows use disjoint edges independent of the principal data.
The pair \(w,\bar w\) enters as one real vector summand per edge and color.
Under the center trace test the projected real Gaussian covariance has trace at least \(asn/2\) and operator norm at most \(C's\).
Indeed its trace is the projected complex second moment, and every real unit functional is the real part of a complex unit functional.
At most \(4qn\) eigenvalues below \(as/(16q)\) contribute at most \(asn/4\), leaving at least \(an/(4C')\) eigenvalues above or at this threshold.
The Gaussian lower tail thus has an exponent independent of \(s,L\).
Off \(o(n)\) deterministic rows the real projection tails are bounded by \(CL^2\) times vanishing row tails from (L-off) at fixed \(L\).
Normalization works for positive limiting variance, and zero limiting variance needs only the second moment.
The continuity-cell coupling hence works uniformly at fixed accuracy by subsequence compactness of covariances.

Independent couplings with sufficiently small failure probability \(p\) give \(2^np^{\tau n/2}\le e^{-n}\) for exceeding the failure budget after deterministic exclusions.
Clipping the net error in both orientations costs \(C_\tau\eta'\) after further erasures.
One takes the Gaussian union bound over possible erasures without conditioning on their success, and over possible \(J\) without conditioning on the witness.
The common input failures are counted once.
With \(\delta,\tau\) small enough for the set counts, take \(\eta',\gamma\) small fixed multiples of \(s\).
The remaining entropy is \(O_{a,\tau}(sn\log(1/s))+O_{a,\tau,s}(1)\) by packing in the fixed radius ball even with capped centers.
For small \(s\) this entropy is below the available exponential rate and the errors fit inside the Gaussian radius of order \(\sqrt s\) after normalization.
All these choices can precede \(L\).

### Identification and signed alternatives

The graph projection is bounded above by \(G_iG_i^*\), so (4) and the rank bound give the first estimate in (5) by expanding the squared projection distance.
The trace error against the complementary graphs is \(O(\sqrt a\,n)+o(n)\).
The lower bound on the top marginal and upper bound on the bottom marginal then give a fixed positive mean squared mass of \(H_i\) for all sufficiently small \(a\).

On regular columns use \(\Pi-P\) in Hilbert–Schmidt norm on the bounded part and in operator norm on the remainder.
Changing the parameter back to \(t\) costs \(O(a\sqrt n)+o(\sqrt n)\).
The row map \((1_q,-H_i)\) reads \(DT_i-H_iD^{\mathsf T}\) on the diagonal up to terms of total squared size \(o(n)\) by (D-trunc).
That condition also bounds the irregular count by \(o(n)\).
Restoring the drift costs \(O(an)+o(n)\) in squared norm by boundedness.
For the off-diagonal part each missing row or column set restricts the bounded part to rank \(O(an)+o(n)\) and the remainder still has Hilbert–Schmidt norm \(o(\sqrt n)\).
Thus (3) supplies the two residuals required in the coefficient criterion with sum at most \(Ca+o(1)\).
No inversion of \(D\) or identification of \(T_i\) with \(H_i\) occurs.

I checked the uniform separation by following a hypothetical vanishing-residual sequence.
The mean mass and boundedness allow a good reference site with nonzero limiting output map and a good triangle through it.
The two orientations give conjugate products of the normalized reflected phases.
The limiting drift identity and one orientation intertwine strictly expanding tuples, so both maps are invertible by the image and kernel dimension inequalities.
Every active color then forces the two products to agree in the limit, giving one sign per color and vanishing \(r\) after normalization.
For another good site a common neighbor gives identical relative phases for its input and output comparisons.
Relative to the invertible reference pair the limiting maps therefore intertwine the original tuple with itself.
Subtracting an eigenvalue from both makes the first map singular, so both differences vanish, and activity forces the common scalar to have modulus one.
Compactness makes this comparison uniform over good sites.
Consequently \(\rho_{il,j}=\sigma_j\lambda_i\bar\lambda_l+o(1)\) on all but \(o(n^2)\) ordered pairs, giving the stated \(d_n\) with the same sign choice.
The minimizing signs may vary with \(n\).
This proves the required separation for fixed \(\epsilon\), allowing \(a\) to be chosen before the projection parameters.

The witness event is measurable by exhausting the exceptional coordinates with closed balls and using compactness of all the remaining witness variables.
The deterministic distances are minima of continuous functions over compact sets.
Conditioning on independent prior specifications preserves the array law and the bounds above, so integration gives the claimed extension.

### Source coverage

I checked the triangular clipping argument against the recorded symmetrization estimate of [BCH24, arXiv v2, Section 4.2, Lemma 4.1](../literature/BCH24/Yin_U001.md#bch24-u001) and the scalar projection comparison against [Chi21, arXiv v1, Section 3, Theorem 3](../literature/Chi21/Yin_U001.md#lindeberg-array).
Each triangle separately has independent rows with variance at most \(1/n\) on unit vectors.
The normalized positive-variance projections satisfy the scalar Lindeberg hypotheses above.
I used those source inspections without reauditing the original papers.
I found no unresolved source attribution or mathematical dependency for this implication.
This review excludes the amplification and specialization assertions of the coefficient criterion and any Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Site test](../../claims/Yin_C_F0408_v2.md#statement) | Full implication, exceptional values, cap order and independent prior specifications. |
| [Finding](#finding) | [Uniform comparison](../../claims/Yin_C_F0408_v2.md#law) | Whole proof beginning with the reflected expectation, truncation and simultaneous control of both lists. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0408_v2.md#projection) | Both fitted graphs, sampling, old data, cross comparison, erasures and parameter order. |
| [Finding](#finding) | [Identification](../../claims/Yin_C_F0408_v2.md#identification) | Mass, regular columns, separate residuals, sign test and conditioning. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, reflection, (L-off) and (D-trunc). |
| [Finding](#finding) | [Coefficient test](../../claims/Yin_C_F0424_v1.md#statement) | Strict expansion, distances, two-map residual and uniform separation in part 3. |
| [Finding](#finding) | [Site conventions](../../claims/Yin_C_F0408_v1.md#statement) | Compact parameter family, Lipschitz bounds, cap and exceptional-site conventions. |
| [Finding](#finding) | [Input estimates](../../claims/Yin_C_F0408_v1.md#input) | Zero-diagonal decomposition (4), diagonal truncation and clipped rows. |
| [Finding](#finding) | [Projected rows](../../claims/Yin_C_F0408_v1.md#projection) | Argument for (9) including (10)–(11), adapted to bounded drift. |
| [Finding](#finding) | [Joint margins](../../claims/Yin_C_F0424_v1.md#pairs) | Duality, both noise margins, invertibility and scalar endomorphisms. |
| [Finding](#finding) | [Covariance](../../claims/Yin_C_F0408_v1.md#covariance) | Auxiliary diagonal, marginal bounds, Schur complement and common sampling. |
| [Finding](#finding) | [Projection distance](../../claims/Yin_C_F0408_v1.md#identify) | Comparison through (13) and positive mass of the output maps. |
| [Finding](#finding) | [Three sites](../../claims/Yin_C_F0424_v1.md#triangles) | Both orientations, common phases, synchronized signs and uniform separation. |
| [Finding](#finding) | [Phase convention](../../claims/Yin_C_F0406_v3.md#statement) | Ordered pairs and the single choice of site phases for all active colors. |
| [Finding](#finding) | [Weak law](../../claims/Yin_C_F0397_v1.md#weak) | Zero-diagonal singular counts outside semicircular support. |
| [Finding](#finding) | [Mean tails](../../claims/Yin_C_F0393_v1.md#mean) | Second-power tails with zero diagonal. |
| [Finding](#finding) | [Clipped rows](../../claims/Yin_C_F0399_v1.md#proof) | Item 1 at fixed fractions in both orientations. |
| [Finding](#finding) | [Cross comparison](../../claims/Yin_C_F0399_v1.md#cross) | Real projections, singular covariance limits and independent couplings. |
| [Finding](#finding) | [Triangular clipping](../../claims/Yin_C_F0398_v1.md#spread) | Independent rows within each triangle and symmetrization. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | Section 4.2, Lemma 4.1, contraction and clipping estimate. |
| [Finding](#finding) | [Chi21](../literature/Chi21/Yin_U001.md#lindeberg-array) | Scalar triangular-array theorem for normalized real projections. |
