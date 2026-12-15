---
author: Yin
---

# Independent review of alignment after eliminating large diagonal entries

## Finding

At 2026-12-15T17:33 UTC I checked the statement and full argument of the [F0421 v1 candidate dated 2026-12-15T17:31](../../claims/Yin_C_F0421_v1.md#decision-alignment-candidate) for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my findings from the candidate, the Task scope, the mathematical inputs and the applicable rules without previous review conclusions, proposer discussion or defenses.
I then compared the earlier independent findings on the four Claim inputs at the scopes described below.

The argument proves the symmetric exclusion and the necessary odd vertical dimension in the skew approximation.
The same chosen sets serve every fixed specification, with the asserted probability limits along further subsequences for each deterministic gauge sequence satisfying (1).
The skew conclusion permits the approximating space to depend on the sample.
It gives no converse or exclusion of all skew witnesses and leaves the convergence questions of [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) open at this step.

### Selection before the rate and the witnesses

For a subsequence with positive lower probability of the joint event, the rank test on the full inputs gives the matching hypothesis with an unrestricted constant.
Here \(\|K_j\|\ge\|B_j\|/\|S^{-1}\|\), and the coefficient tuple remains independent of the primed arrays.
Reversing an edge preserves the modulus of the defect difference.
Thus doubling the unordered sum of exceptional probabilities still gives \(o(n)\) off the discarded sites.
The weighted mass of each edge in (4) before division by \(n^2\) is at most \(n\mathbb E|\Delta|^2=2\).
Off the discarded rows and columns the large differences contribute \(o(1)\) by the cutoff, and the other phase errors equal \(|\Delta'-\sigma_j\overline{\Delta'}|/|\Delta|\le n e^{-bn/2}\).
The latter bound times \(e^{n/l}\) tends to zero, so both gauge costs vanish.

For one active color the two sets of failing directions together have weighted mass at most \(1/2\) whenever both edge costs are below \(1/4\).
The mass is at least one on all but \(o(n^2)\) edges by the common cutoff.
Cancelling the common direction in the two successful tests gives the squared phase comparison.
Taking one row with \(o(n)\) failures gives the scalar \(\lambda\).
The coefficient difference in the reflected term has modulus \(|\Gamma_{ii}^2-\Gamma_{hh}^2|\).
It vanishes on every diagonal, and off a set of \(k_n=o(n)\) sites it is at most \(4e^{-n/l}\).
The exceptional rows and columns cost at most \(2qk_n\) in rank and \(O(k_n)\) in expected squared off-diagonal Hilbert–Schmidt norm for fixed coefficients and colors.
The other entries cost \(O(ne^{-2n/l})\) in that expectation.
Thus the hatted mean defect is \(o(n)\), and polynomial off-diagonal norm bounds suffice for the transferred rank estimate.
The two Schur residuals transform by \(\Gamma\) and \(\lambda\bar\Gamma\), respectively.
In (2) only the alignment uses the phase comparison, losing at most \(2p_n^2e^{-n/l}\) outside the enlarged exceptional set.

Put \(\alpha=1/(2l)\).
The clipped minimum \(v_n\) lies on the grid of multiples of \(1/n\).
Consequently the floors in the slow selection preserve each fixed \(1/k\) test.
For any further subsequence and \(s_n=o(n)\), both \(s_n/n\) and \(m_n/n\) eventually lie below \(1/k\).
The limsup in (5) is at most \(\lim_n\mathbb P(v_n\le1/k)-p\) for every \(k\).
Positive lower probability of the transferred event therefore forces \(p>0\) and, by convergence of the normalized hatted mean along the extracted sequence, zero limiting mean defect.
When both rank tests hold, the difference of the two approximations has rank at most \(m_n+s_n<n\).
Every singular value of \(H-H_{\min}\) repeats \(n\) times under tensoring with the identity.
This gives the claimed norm estimate even at equality with the error threshold.
The simultaneous defect estimates apply to the minimizer, and only the constant estimate requires transfer.
The argument works for every witness on the successful sample.

The probabilities and deterministic choices in this step use the prescribed laws before \(T\) is selected.
There are countably many specifications, integers \(l\) and probability tests, so successive subsequences and a diagonal choice suffice.
At each finite stage the new deterministic exceptional sets and physical spaces cost \(o(n)\) sites and dimensions, respectively.
The sites above one cost \(o(n)\) in expectation by (D-trunc).
The marked endpoints have the same size bound and membership on \(A\) uses just edges touching \(A\) and the independent data.
Taking successive size ranges sufficiently late preserves the reserved row bounds for each fixed specification, including when the number of channels differs between specifications.
One may impose the fixed spread tests first for integer widths and list bounds and rational positive exponents, then weaken the thresholds.
Appending zero coefficients for inactive colors preserves irreducibility and the joint kernel margins.
The compatibility assertions retain the original independence and correction requirements at each application.

### Channels and the ordinary square

Write \(H_c=G^{-1}SR-S\) to distinguish the rank-test constant from the later ordinary correction.
The exact residual identity is
\[
 DR-G\widetilde D
 =G\left(H_c+\sum_j(1-\sigma_j)d_jK_j\right)
        +\sum_jd_j(K_jR-GK_j).
\]
In the kernel at zero shift, \(SR=GS\) implies \(B_jR=RB_j\) for every \(j\), so any eigenspace of \(R\) is invariant under the tuple.
Irreducibility forces \(R=G\) scalar.
The compact coefficient and inverse bounds give a uniform gap off this line, persisting for small shifts.
The transpose interchange sends the residuals to their transposes times \(-\tau\sigma_j\) and \(-\tau\), respectively.
The antisymmetric part of a minimizing pair is perpendicular to the scalar line and hence exponentially small on the event.
The unit pair approaches the line as the shifts vanish, giving bounded inverses for its average.
The original pair has norm between \(p_n^{-1}\) and a fixed multiple of \(p_n\), so its scalar coefficient and reciprocal are subexponentially bounded.
The minimizing pair and its average use only \(B,S\) and the diagonal shifts.
After the scalar rescaling, \((C\widehat L)^{\mathsf T}G_*^{\mathsf T}\widehat z=(S\widehat L)^{\mathsf T}\widehat z\) exactly.
Thus the approximation of the original pair costs an error in alignment alone.

The shifted-copy identity on \(I\) multiplies coefficient errors only by polynomially bounded inputs, since each diagonal there has modulus at most one.
Subtracting the shifted copy gives (7) with its factor \(1/2\).
The common range estimate passes to this possibly random restriction because projection outside \(\pi_I\mathcal L\) kills the restricted old range.
Restoring marked entries adds outputs on \(P\cap I\), and the unmarked entry errors cost at most \(O(n e^{-\alpha n/2})\) in norm.
For \(Q=\pi_{\mathcal D}\) one has \(Q^{\mathsf T}=Q\) and \((P_1-P_0)^{\mathsf T}=-\tau(P_1-P_0)\).
Consequently \(\|(P_1-P_0)(1-Q)\|=\|(1-Q)(P_1-P_0)\|\), which is at most \(e^{-\alpha n/5+o(n)}\) by the shifted estimate and (7).
Compressing the recorded approximation on both sides gives a polynomially bounded \(R_0\) with the asserted error.
The ranges of the cross term and its adjoint use only the indicated columns by Hermitian reflection.
No estimate multiplies the approximation error by \(\widehat M_{T,T}^{-1}\).

### Spread, conditioning and the graph

Pulling back the two cross ranges gives \(X_{j,I,T}\) and \(\widehat U_{l,I}^2\bar X_{j,I,T}\) up to invertible right factors.
The listed physical image and coordinate space cover the other terms of \(\mathcal D\).
Site phases preserve block detection moduli on both sides of the spread test.
Multiplying by \(C^{-1}\) preserves \(\mathcal D\), and \(H^{\mathsf T}\) has range there by conjugation invariance.
Equation (6) and the decomposition therefore give a residual modulo \(\mathcal D\) for \(\widehat M_{I,I}(\widehat y-z_0)\).
The mean squared site drift is \(o(1)\) in probability by the truncated square bound, so one may impose a deterministic vanishing rate outside a negligible event.

For example the preceding errors through (7) and in the difference residual are at most \(e^{-\alpha n/5+o(n)}\), allowing all subexponential factors.
If the difference norm exceeds \(e^{-\alpha n/12}\), normalization makes the residual and the norm off \(F\) at most \(e^{-\alpha n/10}\) eventually.
Width-one spread with detection exponent \(\alpha/20\) contradicts \(|F|=o(n)\).
This proves full alignment and gives (4) of F0420 at exponent \(\alpha/16\), since \(P_0^{\mathsf T}=\tau P_0\).

For that application the polynomially bounded correction in \(P_0\) is \(-R_0\), the unrestricted small error is \(-E\), and \(H\) is allowed arbitrary norm.
The eliminated inverse is known from the first exposure and can be assigned a default on failure.
The remaining records need only the individual marked edge values and flags.
For a bounded deterministic deletion list, eligibility outside \(A\cup T\) is decided before any fresh trial.
Freezing its incident edges leaves all remaining trial edges independent with their original laws, up to deterministic phases.
The deleted list adds bounded cost to every fixed prefix erasure, leaving \(n-o(n)\) available rows.
Defaults substituted in a trial reproduce the actual data when the restored sites miss nonzero record endpoints.
This comparison never conditions the trial law on observing defaults, on (3) or on the alignment event.

F0420 thus excludes the symmetric event.
For the skew sign \(q\) is even, so \(q|I|+h_0\) odd forces \(h_0\) odd, excluding also the zero-dimensional correction space.
The full polar frame gives projection distance \(O(e^{-\alpha n/64})\).
The graph of zero on \(\mathcal D^\perp\) is an orthogonal summand and has zero bilinear cross terms by conjugation invariance.
The shear preserves the form since \(P_0+P_0^{\mathsf T}=0\) and preserves the vertical intersection exactly.
Each directed distance increases by at most the product of the norms of the shear and its inverse, polynomial here.
Perturbing the final graph by \(E\) costs at most \(\|E\|\) in either direction by keeping its first coordinate fixed.
These bounds allow, for instance, \(c=\alpha/128\).
All witness tests use compact bounds or countable unions of them.
For the vertical dimension test one can impose rank \(r\) on the first projection of an orthonormal frame by requiring its \(r\) largest singular values to be at least \(1/k\) for some integer \(k\), with all others zero.

### Source scope

I found no unresolved source use or attribution in the new argument.
I checked the interfaces against the independent findings on [defects](Yin_R_F0416_v1.md#finding), [channels](Yin_R_F0417_v1.md#finding), [reserved rows](Yin_R_F0423_v1.md#finding) and [graph extension](Yin_R_F0424_v1.md#finding).
Only the channel algebra and the ordinary-square shifted-copy identity are used from F0413.
Its logarithmic diagonal hypothesis and its full exclusion are unnecessary here.
The remaining new estimates are elementary probability and finite-dimensional calculations.
I did not repeat the external proof audits underlying the accepted inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Alignment](../../claims/Yin_C_F0421_v1.md#statement) | All specifications, subsequences, gauges, deletions, rank test on full inputs, both signs and graph distance. |
| [Finding](#finding) | [Gauges](../../claims/Yin_C_F0421_v1.md#gauge) | Full proof beginning with (4), the matching implication and transfer of the same witnesses. |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0421_v1.md#preparation) | Countable extraction, slow lists, (5) and comparison of the two constants. |
| [Finding](#finding) | [Channels](../../claims/Yin_C_F0421_v1.md#channel) | Gap, exact transformed residuals, (7), recorded compression and unbounded elimination. |
| [Finding](#finding) | [Graph tests](../../claims/Yin_C_F0421_v1.md#extension) | Full alignment, conditional experiments after deletions, both signs, shear and error. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, Hermitian reflection, second moments, (L-off) and (D-trunc). |
| [Finding](#finding) | [Reserved rows](../../claims/Yin_C_F0419_v1.md#statement) | Permitted spaces, lists, revelation and fixed-width spread on either side. |
| [Finding](#finding) | [Compatibility](../../claims/Yin_C_F0419_v1.md#compatibility) | Original elimination and two-level applications under their own hypotheses. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_F0419_v1.md#direction) | Common cutoff and lower bound on weighted mass. |
| [Finding](#finding) | [Choice](../../claims/Yin_C_F0419_v1.md#exterior) | Two ranges, dependence on the initial data and finite stages. |
| [Finding](#finding) | [Frames](../../claims/Yin_C_F0419_v1.md#frames) | Slow selection and tolerances on the added columns and erasures. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0412_v1.md#matching) | Deterministic discarded sites and probability sum with an arbitrary constant. |
| [Finding](#finding) | [Common defect space](../../claims/Yin_C_F0412_v1.md#statement) | Hypotheses on the full hatted arrays, sparse endpoints and simultaneous estimates. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0412_v1.md#space) | Common output space for all witnesses at the prepared rank. |
| [Finding](#finding) | [Real shift](../../claims/Yin_C_F0412_v1.md#shift) | Diagonal data, small shifts and projection after subtraction. |
| [Finding](#finding) | [Canonical pair](../../claims/Yin_C_F0413_v1.md#canonical) | Uniform channel gap, transpose averaging, rescaling and measurable witnesses. |
| [Finding](#finding) | [Second copy](../../claims/Yin_C_F0413_v1.md#copies) | Identity (5) restricted to the polynomially bounded ordinary square. |
| [Finding](#finding) | [Records](../../claims/Yin_C_F0420_v1.md#data) | Allowed functions, endpoints, diagonal bounds and event convention. |
| [Finding](#finding) | [Augmented spread](../../claims/Yin_C_F0420_v1.md#spread) | Additional bounded deletions and remaining prefix tests. |
| [Finding](#finding) | [Trials](../../claims/Yin_C_F0420_v1.md#restore) | Freezing the deleted edges and matching the trials without conditioning on defaults. |
| [Finding](#finding) | [Common pair](../../claims/Yin_C_F0420_v1.md#statement) | Hypothesis (4), symmetric exclusion and necessary conditions (5)–(6). |
| [Finding](#finding) | [Polar extension](../../claims/Yin_C_F0420_v1.md#extension) | Entire graph, dimension-independent distance and vertical dimension. |
