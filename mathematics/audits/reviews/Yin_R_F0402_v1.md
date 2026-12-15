---
author: Yin
---

# Principal deletion and planar logarithms for a complex Wigner sum

<a id="finding"></a>
## Independent finding

At 2026-12-15T13:17 UTC an isolated Codex reviewer for Yin checked the complete [F0398 v1 argument](../../claims/Yin_C_F0398_v1.md#proof) and the [two sets of conclusions](../../claims/Yin_C_F0398_v1.md#statement) in the candidate dated 2026-12-15T13:13.
The reviewer took no part in proof development and received the candidate, Task scope, rules and necessary mathematical inputs without development discussion, author defenses or earlier verdicts on this proof.
After forming initial findings the reviewer checked the existing [tail review](Yin_R_F0397_v1.md#power-tests) and [product review](Yin_R_F0401_v1.md#finding) for the unchanged input claims.

**Mathematical finding.**
Under (L-off) and (1) the argument proves (2) and the equivalence of (3), weak Brown convergence and convergence in some or every finite local \(L^q\) norm for \(q\ge1\).
The additional edge hypotheses imply (3).
The coefficients and number of colors are fixed, and the centered strict-upper normalization remains in force in the necessity direction.
The probability-one event is for each qualifying coupling separately.
For arbitrary supports (3) remains a condition to verify.
The result concerns the [planar limit](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and [local potential norms](../../tasks/Yin_T_F0012_v4.md#axis-c-modes).
It gives no prescribed-shift determinant limit for [affine pencils](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) or [scalar polynomials](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions).
Task completion lies outside this review.

### Tails and conditional row bounds

With \(g\) active colors the modulus of the sum is at most \(g\) times the maximum modulus of its scaled summands.
When the former exceeds \(t\), the latter exceeds \(t/g\), and the squared moduli obey the same bound with factor \(g^2\).
This transfers the averaged tail condition in both orientations.
The second moment is \(1/n\) by centering, independence and the coefficient normalization.
For the diagonal moment implication the expected sum of the squares of the normalized diagonal entries \(D_{ji}\) is \(O(1)\) per color.
Bernstein applied after truncation at one and the large-entry estimate of F0393 with exponent \(1/2\) give a vanishing average of \(\log(1+|D_{ji}|)\) by Cauchy–Schwarz below one and the power bound above one.
The combined log is bounded by the sum of these logs.
For general (1), grouping pairs using \(s_{2i-1}^\downarrow(H+K)\le s_i^\downarrow(H)+s_i^\downarrow(K)\) costs only a constant factor.
The bounded shift costs \(O_R(\rho)\) on the leading fraction, and the bounded average half power off the diagonal controls the large positive logs uniformly.
This proves (5) without a bound on the largest diagonal.

For a good entry the loss from the difference second moment \(2/n\) is at most \(4\beta_n/n+4/(n^2\eta_n^2)=o(1/n)\).
On the retained event the truncated square in (4.8) of Bai, Cui and Hu dominates \(|d|^2/(u^2+4\eta_n^2)\) for each indicated coefficient.
Only distinct unordered pairs in one row are used.
After conditioning on an independent projection, each indicated coordinate of \(Qg\) has variance at least \(a^2\).
Markov on the number below \(a\sqrt u\) needs no coordinate independence.
Using (6) at relative radius \(\sqrt u\) and the conditional complex Gaussian bound \(1-e^{-1}\) gives (7).

### Common exceptional coordinates and compression

In each strict triangle the rows use disjoint edge sets and the row variance is at most \(1/n\) on unit vectors.
Symmetrization and contraction therefore use \(\mathbb E\|T^*\varepsilon\|^2\le n\).
The four real and imaginary bounds can each be made strictly less than \(1/32\) outside summable events, and the triangle inequality then gives the required \(n/8\) bound.
For fixed \(F\) all edges tested from its complement into \(F\) are again disjoint between rows.
Use (6) with \(\theta=\vartheta/20\) and \(a=1/3\), so the small-square probability is \(O(c_1+\eta_n/\sqrt\vartheta)\).
The copied count has conditional mean at most \(n/20+o(n)\).
Independent swaps give the exponent \(-n/32\) for any one pattern, and contraction off the hyperplanes preserves every closed-test indicator.
The logarithm of the pattern and support count is \(O(n\vartheta\log(1/\vartheta))\), which leaves a summable bound even with \(6m\) sites.
The spare thresholds justify approximation and \(n/2-6m>n/3\) eventually.

On \(F^c\) the diagonal has modulus at most one.
Choose \(c_2\) so that \(K\sqrt{c_2}<c_1/4\) and \(1/8+32c_2/c_1^2<1/3\).
The leakage estimates then contradict the lower count whenever the asserted norm bound fails.
Condition (1) supplies \(o(n)\) initial exceptions.
At the first crossing of \(m\) added sites the total size is below \(6m\), and disjointness supplies at least \(m/4\) coordinates of variance at least one.
The expected fraction of Gaussian failures there is at most \(1-e^{-1/4}<1/4\).
Thus with probability exceeding \(1/2\) at least \(m/10\) entries are large, while the expected exterior energy is at most \(5cm\).
Taking \(5c<c_2/2\) proves (8) with \(c\) independent of \(\vartheta\).

For an isometry onto \(V\), the residual contributes at most \(2d e^{-2\ell}\) to the bound on \(cq u_q^2\), and the row tail has coefficient \(1+2R^2\).
Hence the recurrence holds with \(C=\max(2,1+2R^2)/c\).
For \(j_0<m\) iteration costs at most \((em/(j_0+1))^C\), including \(j_0=0\), and for \(j_0\ge m\) monotonicity suffices.
The exponential margin \(1/5-4(1+C)\alpha>1/10\) absorbs the power of \(n/d\).
The resulting squared projection bound leaves at least half the dimensions with the asserted small norm.
Including both high singular subspaces bounds the error for \(X\) and \(X^*\), whose compressions have identical singular lists.
Only the additive level threshold needs the high singular cutoff.

### Principal deletion and integration

Failure of the first bound in (10) ensures the logarithmic threshold in (9) for \(d\ge k/2\) after enlarging \(C_R\) and the starting level.
Failure of the second rules out \(k_{M_U}(\alpha\ell)\ge d/2\).
At step \(j\) the left and right spaces lose at most \(j-1\) and \(j\) dimensions respectively, both at most \(k/2\).
The current left coordinate can be chosen in at least \(m/2\) good ways.
Zeroing the current coordinate on the right as well makes restriction isometric with residual at most \(e^{-\ell}\) for the principal matrix.
Thus each visible right coordinate retains modulus at least \(e^{-\ell/10}/2\) after projection, giving the required diagonal test.
Dividing the left residual bound \(e^{-\ell}+e^{-\ell/2}\) by \(e^{-\ell/10}\) gives (11).

For a fixed list, all tests at later indices depend only on the principal matrix on \(J_j\).
Neither orientation of any edge from \(i_j\) to \(J_j\) has been revealed.
Consequently (7) applies with \(ua=2e^{-2\ell/5}\), without conditioning on the chosen singular spaces.
Since \(m\ge\vartheta n/2\) eventually, the expected count divided by the required count is at most \(e^{-12d_0}\).
The projection tests are Borel, and summing the expected exceptional areas over the levels and sizes works under every coupling.

The compression estimate puts the supremum over subspaces outside the integral, since \(U\) is fixed as \(z\) varies.
The scalar negative log and its square both have integral \(\pi/2\) over the plane.
Together with (5) this gives the small compression integral and the whole-space \(L^2\) bound that controls discarded sets.
Layer counting removes exactly the first \(h\) terms via \((k_M(t)-h)^+\).
The dyadic weights for a compressed singular value sum to at most \(2\log^-s/\alpha\), so the factor \(8/\alpha\) stays fixed as \(\vartheta\downarrow0\).
This proves (2) using countably many radii, levels and fractions.

F0397 applies at each fixed shift to the active zero-diagonal colors.
By (1) the restored diagonal above any fixed positive tolerance has rank \(o(n)\), with the remainder bounded by the tolerance.
Fubini gives the needed almost-everywhere weak singular limit.
The free negative log is locally integrable by the Brown formula and boundedness of the positive part.
After removing upper cutoffs by (5), subtraction of the ordinary potential from the lower-clipped one gives a nonnegative error.
At fixed \(L\) the bottom contribution differs from its unclipped loss by at most \(|D_R|Lh/n\).
This proves both directions of the residual criterion.
The Laplacian yields vague convergence to a probability, hence weak convergence.
In reverse, the exterior-power inequality at \(K\) and (5) give uniform positive eigenvalue log tails beyond \(K^2\), so the centered kernel gives all finite local norms.

### Conditional edge tests and consequences

Freezing all data except the indicated real coordinate leaves a quadratic or lower-degree polynomial.
At \(t=0\) the determinant is a degree \(n\) polynomial in \(z\) with nonzero leading coefficient.
The exceptional identically zero cases thus have area zero for each conditioning.
Each complex root tests at most one real interval, giving total expected area \(O_R(n^{-4})\) over all coordinates.
The second moments give a summable \(O(n^{-3})\) union bound at modulus \(n^2\) for normalized off-diagonal entries.
These marginal estimates allow arbitrary dependence across sizes, including when using auxiliary representations.

The two directed increments are \(c_j\gamma\) and \(c_j\bar\gamma\).
The two-by-two determinant expansion therefore has quadratic coefficient \(-c_j^2(G_{aa}G_{bb}-G_{ab}G_{ba})\) after division by the current determinant.
In the first alternative the linear system after dividing out \(c_j\) has determinant of modulus at least \(2\delta_n\).
In the second, weighting by the actual coordinates reconstructs both opposite entries because there is no offset.
Summing the resulting pair bounds in \(MG+GM\) and excluding the diagonal disks costs \(O(n^6\delta_n^{-2})\) for each diagonal inverse entry.
The quadratic identity bounds the smaller opposite entry by the same order, and one linear identity bounds the larger one.
The constants can use the minimum nonzero coefficient modulus.
The operator norm costs one further factor of \(n\), so (4) makes the bound on \((h/n)\log^-s_1(z)\) tend to zero.
The disk \(L^2\) bound handles the exceptional area.
For the Gaussian example with normalized coordinate deviation \(\sigma_n\), one may take \(\delta_n=\min(n^{-10},n^{-7}\sigma_n)\) with orthogonal directions.

The one-factor case of F0397 requires the log condition separately in probability for every active color, supplied here by the separate almost-sure conditions.
The bounded raw diagonal hypothesis supplies these for every coupling.
Weak convergence in probability implies convergence of bounded test expectations, completing the equivalences.
Factoring \(p(y)-z\) with multiplicities, determinant multiplicativity and the Brown formula give the potential of the pushforward by \(p\), including zero determinants.
Ordinary spectral mapping supplies the matching weak convergence.
After dropping inactive letters, the compact target and array assumptions give item 3 of F0393 for each positive-degree evaluation, including convergence to zero of every positive finite moment of each local norm error under the raw diagonal moment bound.
Constants have identical finite and limiting potentials almost everywhere.

### Source scope

I checked [Bai, Cui and Hu, arXiv v2, pp. 8–14](../../literature/pdf/BCH24--arxiv-v2.pdf#page=8) and [pp. 21–22](../../literature/pdf/BCH24--arxiv-v2.pdf#page=21) against the cited unit.
Equation (4.8) applies to independent summands and the estimates of Lemmas 4.1–4.3 and Section 4.7 are adapted at the interfaces checked above.
The circular-law theorem for independent directed entries is not used.
I checked [Haagerup and Schultz, author edition, pp. 7–8](../../literature/pdf/HS07--author.pdf#page=7), Proposition 2.5 and Theorem 2.7, equations (2.13) and (2.15)–(2.17).
All free factors are bounded in the stipulated finite tracial algebra and hence have finite positive logarithmic part.
I accept the source inputs at these scopes without a fresh audit of their full proofs or underlying references.
I found no outstanding source issue for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0398_v1.md#statement) | Fixed normalized linear form, combined diagonal condition, (2) and the pathwise equivalences for each coupling. |
| [Finding](#finding) | [Edge hypotheses](../../claims/Yin_C_F0398_v1.md#smoothing) | Both alternatives, Gaussian example, necessity assumptions, weak and potential conclusions and scalar polynomial images. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0398_v1.md#proof) | Whole proof through the polynomial conclusions, including (5)–(7) and all direct interfaces. |
| [Finding](#finding) | [Exceptions](../../claims/Yin_C_F0398_v1.md#spread) | Triangle split, uniform sparse tests, diagonal leakage and simultaneous witnesses in (8). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0398_v1.md#compression) | Both adjoints, recursion, projection dimension and uniform exponent in (9). |
| [Finding](#finding) | [Principal deletion](../../claims/Yin_C_F0398_v1.md#deletion) | Both dimension losses, reverse exposure, list counting and almost-sure exceptional areas in (10)–(11). |
| [Finding](#finding) | [Integration](../../claims/Yin_C_F0398_v1.md#integral) | Fixed compression, layer counts, order of limits, clipping and weak equivalence. |
| [Finding](#finding) | [Derivatives](../../claims/Yin_C_F0398_v1.md#derivatives) | Conditional roots, reflected increments in (12), inverse bounds, (3) and spectral mapping. |
| [Finding](#finding) | [Model](../../tasks/Yin_T_F0013_v2.md#input-model) | Centered unit raw strict-upper second moments, reflection, within-size independence and averaged Lindeberg tails. |
| [Finding](#finding) | [Bai, Cui and Hu](../literature/BCH24/Yin_U001.md#bch24-u001) | Sections 4.1–4.3 and 4.7 of arXiv v2 at the adapted scopes above. |
| [Finding](#finding) | [Singular comparison](../../claims/Yin_C_F0397_v1.md#weak) | Zero-diagonal active inputs at fixed shifts and rank and norm comparison. |
| [Finding](#finding) | [Converse](../../claims/Yin_C_F0397_v1.md#statement) | Mean weak implication for one factor with separate active diagonal control. |
| [Finding](#finding) | [Array tails](../../claims/Yin_C_F0393_v1.md#statement) | Item 3 conditional on almost-sure weak convergence for the linear form and its positive-degree scalar images. |
| [Finding](#finding) | [Pathwise estimates](../../claims/Yin_C_F0393_v1.md#paths) | Half-power estimate and diagonal truncation under the stated moment bound. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_F0393_v1.md#proof) | Leading singular lists and positive eigenvalue log tails. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Weak convergence plus convergence of positive log means yields all finite local norms. |
| [Finding](#finding) | [Brown formula](../../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7, distributional Laplacian, local integrability and pushforward potentials. |
| [Finding](#finding) | [Multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Proposition 2.5 for bounded scalar polynomial factors, including zero determinants. |
