---
author: Yin
---

# Brown convergence in probability for affine realizations with injective free denominator

## Finding

At 2026-12-15T18:53 UTC I independently checked the complete [F0418 v6 candidate](../../claims/Yin_C_F0418_v6.md#decision-injective-candidate) dated 2026-12-15T18:50 UTC for Yin.
I worked in an isolated Codex context outside proof development.
I formed my findings from the candidate, the relevant Task scope, mathematical inputs and applicable rules before consulting the separate findings on the inputs.
No development dialogue, strategy notes or proposer defenses were supplied.

The proof establishes (1), both regularizations and the stated potential conclusions under free injectivity, including when the numerator at zero input is identically singular in the level.
The positive perturbation assertion holds for each deterministic sequence.
The exact assertion controls intersections even along sizes of zero success probability.
It gives conditional convergence along subsequences with success probabilities bounded away from zero.
There is no conclusion of eventual exactness, convergence for a pseudoinverse prescription or almost-sure convergence of the measures here.
This is a review of an intermediate result for [F0012 v4](../../tasks/Yin_T_F0012_v4.md#contract).

### Free and finite invertibility

The strict-upper average in the candidate equals \((N-1)/(2N)\) times the raw off-diagonal Lindeberg average.
The diagonal average is precisely (D-trunc).
A shrunk coefficient subspace of \(Q\) would map a free source projection into a target of smaller trace, contradicting injectivity by polar decomposition.
The affine dichotomy therefore gives \(l(Q(s))>-\infty\).
In the positive logarithmic class, \(Q(s)^{-1}\) and the products defining \(R(s)\) are admissible by using matrix corners.
The two Schur shears have determinant one by multiplicativity and unitary conjugacy to their inverses.
The diagonal trace weights are \(m/(m+h)\) and \(h/(m+h)\), giving (2) with the Brown potential and finite \(\ell(\mu)\).

An auxiliary normalized GUE tuple has the required fixed laws and excludes every noisy obstructed block by its planar strict uppers.
A block with no noise and no shrinkage is invertible.
One path of eventual invertibility supplies a witness for \(Q\) in every size \(u\ge n_0\) for a fixed \(n_0\).
The projection onto any \(u\)-site principal tuple is surjective on the real Hermitian coordinate spaces, so the nonzero polynomial test applies regardless of the normalization at the ambient size.
For a fixed sample with invertible restricted denominator the leading coefficient of the numerator is \((-1)^{mu}\det Q(W_{\rm res})\) at degree \(mu\).
The finite union over physical subsets of size \(u\ge n_0\) and integration over an independent level give simultaneous invertibility, including for the random sets used later.
The full and eliminated sets contain at least \(n_0\) sites, and the bounded ordinary deletions preserve the first \(n_0\) eliminated sites.

One witness alone gives an invertible evaluation over \(\mathbb C(w)\) for the numerator.
The strict flag uses separate left and right changes on channels and so commutes with every physical restriction.
The original log determinant on \(u\) sites equals the sum of the diagonal log determinants plus \(u\beta\), with the two minus signs in \(\beta\) required by \(U L_w V\).
Over the field the determinant factors are nonzero whenever their product is nonzero.
This also follows for each restricted sample from the nonzero leading coefficient.
At a regular specialization, projecting a source subspace to the last block gives the corresponding lower bound on the last target projection.
The image of the kernel of that projection supplies the remaining dimension by induction.
Thus the full tuple and all its diagonal tuples have no shrinkage.
At each fixed such level the auxiliary Gaussian limits apply to this finite list on one common event.
Dividing the finite factorization by \(N\) gives (3) with weights \(q_\alpha\), without requiring a single event for all levels.

### Clipping and the bordered minors

On each compact set of regular levels the coefficients on all sheets lie in a compact strict family with fixed active sets and positive active norm margins.
The ordinary choice of sites uses only the initial sites, deterministic data and edges meeting the reserved rows.
The construction in [the visibility estimate](../../claims/Yin_C_F0416_v1.md#visibility) is independent of the fixed coefficient bounds.
It therefore works with the same \(T_0\) on both levels and throughout the exhaustion.
The number of large-diagonal sites has expectation \(o(N)\), and on the remaining sites the squared norms of the added diagonal blocks sum to \(o_{\mathbb P}(N)\) by the same truncation bound.
The correction is measurable from the revealed edges, diagonals and level.
Reflection puts its range and its adjoint range in the allowed spans, including for inactive colors retained in the site construction.

Fixed-level weak singular convergence gives the clipped comparison at an independent level by integrating bounded deviation probabilities.
Padding the ordinary square and accounting for the correction costs at most \(3q|T_0|\) ranks.
The second-index estimate controls the negative excess after deleting the first loss, whose clipped contribution at fixed height is bounded.
For \(k=q|T_0|\), \(P=M_{O,O}\) and \(|O|\ge N/2\), the [perturbation bound (7)](../../claims/Yin_C_F0398_v2.md#proof) bounds the change in the top \(k\) positive logs from \(-K\) to \(L\) by \(k\log 2+\sqrt{k}\|P\|_{\rm HS}\).
This is \(o_{\mathbb P}(N)\) since the strict off-diagonal second moments and bounded ordinary diagonals give \(\|P\|_{\rm HS}^2=O_{\mathbb P}(N)\).
Beyond \(k\), rank interlacing bounds the excess above height \(b>0\) by \(\|P\|_{\rm HS}^2\sup_{t>e^b}(\log t)/t^2\).
The finite free logs permit removal of the free clips in probability over the level.
The Schur identity gives the first line of (4) with sign \(-x\).
For a noiseless block the nonzero scalar drift has finite log at every regular level, so \(x/N\) and \(Y/N\) both vanish in probability.

The maximum exterior norm through the rank allowance is the product of the singular values of \(K\) above one.
At order \(r\) the log error in using the maximum absolute minor is bounded by \(\log\binom{q|O|}{r}\), uniformly \(o_{\mathbb P}(N)\) since \(r\le q|T_0|=o_{\mathbb P}(N)\).
Bordering \(H\) by the selected cross rows and columns with zero lower corner gives \((-1)^r\det H\det K_{I,J}\).
This has degree at most \(2q|T_0|\) in the fixed entries including the drift, and the empty order supplies \(\det H\ne0\) in the field.
Given the common data with \(|T_0|\le\delta N\), the area estimate bounds the expected absolute difference of the two log maxima divided by \(N\) by \(O_E(\delta+1/N)\) on a fixed compact patch \(E\) of positive area.
Taking the upper limit, then decreasing \(\delta\) and exhausting the disk proves the last line of (4) without controlling either separate logarithm in mean.

### Transfer of the remaining loss

By interchangeability of the levels a failure of (5) gives (6) along a subsequence with probability bounded below by some \(p>0\).
The finitely many phase distances are deterministic and bounded.
After extraction, each positive limit bounds its pattern away from zero.
For a pattern of zero limit without a form, continuity of the minimum over the normalized matrix pairs and specialization on every sheet give a positive lower bound on each regular compact patch.
If these cases exhausted the patterns, the signed first-index test would force \(x(w)/N\to0\) in probability by exhaustion, contradicting \(x(w)\ge cN\).

For a remaining pattern take the field form and one field choice of basis and square subsystem.
After excluding the additional finite exceptional set, choose by exhaustion a compact patch whose complement in the disk has relative area less than \(p/4\).
Requiring both levels in that patch costs less than \(p/2\) in probability and leaves independent uniform levels under the restriction to the product patch.
The level law remains independent of the arrays.
This gives the uniform inverse and entry bounds for the form and the channel formula near zero shifts.
Since \(t(T_0)=e^{-x(w)}\le e^{-cN}\) on (6), the relative estimate applies with \(b=c\) and \(0<\epsilon<c/8\), even though the events also use \(w'\).
It excludes the positive transpose sign and gives the upper bound on \(\rho_w\) on subevents of positive lower probability.

The choice of \(T\), site gauge and shifts can use the joint law of the threshold.
The construction uses the arrays and deterministic data alone, so the arrays together with these choices are independent of the pair of actual levels in the product law.
Small shifts give a single rational presentation with nonzero denominator and invertible multiplier in the field, outside vanishing probability.
The whole block and its restriction to \(T\) are invertible in that field by the principal determinant argument.
With \(d=q|T^c|>0\), the sign is \((-1)^{d+r}\) for a minor of order \(r\).
When \(d\) is odd the signed empty term vanishes, but invertibility at a regular specialization forces a nonzero signed numerator by the first ratio inequality.
The area estimate therefore compares the two log ratios in either parity, with the same gauge, shifts and sites.
Its error is \(o_{\mathbb P}(N)\) in the product law before imposing (6) or its subevents.

At \(w'\) the ordinary term has polynomially bounded norm outside vanishing probability and the correction has rank at most \(\min(q|T|,d)\).
Write \(t(T;w')\) for the least singular value of the new Schur complement there.
Bounded inversion of the multiplier and the first ratio inequality give
\[
  \min(1,t(T;w'))\le N^{O(1)}\rho_{w'}.
\]
For either elimination, on the common ordinary sites the restricted inverse equals the corresponding compression of the full inverse.
At an exponentially small first value the bottom inverse term retains mass \(e^{-o(N)}\) relative to its norm there by left and right spread, while the complementary inverse has norm at most \(e^{o(N)}\) by the second index.
Comparing in both directions gives the common inverse estimate even for nonnested sets.
Consequently \(x(w')\ge x(w)-\epsilon N-o(N)\) on the retained subevents after removing vanishing probability.
This contradicts (6) with positive probability still available.

### Probability limits and sources

The finite identity is \(mN U_{\mu_N}=\log|\det L_w(W)|-\log|\det Q(W)|\).
The basis term cancels against (3) and taking the difference at the two levels removes the denominator exactly.
The two-level difference of centered errors converges to zero in probability by (4) and (5).
The centered potential errors have uniformly bounded disk \(L^2\) norms, so their difference at the random levels also converges in mean absolute value.
Integrating one level gives disk \(L^1\) convergence in mean modulo a sample constant by Jensen's inequality.
The distributional Laplacian kills the constant and yields vague convergence in probability on a countable class of smooth tests.
Full limiting mass gives weak convergence in probability.

For any deterministic positive scale the Gaussian component gives a density, the squared coefficients sum to one and the two truncation bounds preserve both array hypotheses.
Countably many large sizes can be treated simultaneously for exactness.
At each such size on \(E_N\) inverse and root continuity permit a deterministic scale with intersection error probability below \(1/N\) at tolerance \(1/N\).
Applying the positive-scale conclusion to this sequence yields (1).
Assignments on failures cost at most their probability, while division by the success probability gives the indicated conditional result.
Bounded continuous tests give the mean limits.

At each \(N\ge n_0\) the top degree coefficient is nonzero almost surely at countably many positive rational scales tending to zero.
Analyticity gives an almost surely nonzero germ and invertibility throughout a sufficiently small punctured right neighborhood.
The first nonzero Taylor form is measurable and division by its power of \(a\) gives its projective class in the limit.
Factorization identifies projective classes of nonzero degree-\(mN\) forms continuously with unordered lists on the sphere by the compact-to-Hausdorff bijection in v5.
On \(E_N\) the initial Taylor order is zero and the probability agrees with the exact one.
A separate deterministic approximation in a bounded sphere metric gives the unconditional limit.
Conditional expectation given \(W\) preserves the agreement and contracts the mean absolute errors of a countable dense set of continuous sphere tests.
Continuous majorants near infinity give vanishing expected tails as the disk radii increase, since the target is a planar probability.
Cutting off bounded planar tests therefore permits moving the atom at infinity to zero for either probability.

The centered kernel is bounded and continuous into every stated disk space, with value zero at infinity.
This gives all positive moments of the norm error, using the target on failures for the indicator version.
For finite individual \(\ell\), the norm of the constant difference between the ordinary and centered errors is the scalar error times the disk area to power \(1/p\).
Both triangle inequalities and \((x+y)^r\le\max(1,2^{r-1})(x^r+y^r)\) for \(x,y\ge0\) give the equivalences also for \(0<r<1\).
For \(x_1x_2^{-1}\) the row operation produces \((0,-x_1+w x_2)\) above \((1,x_2)\), and the semicircle law gives zero kernel trace for \(s_2\).

I found no unresolved source use or missing attribution in the new argument.
I checked the unchanged interfaces against the reviews of the [Gaussian limits](Yin_R_F0395_v2.md#finding), [affiliated identity](Yin_R_F0398_v1.md#finding), [weak singular law](Yin_R_F0401_v1.md#finding) and [kernel](Yin_R_F0397_v1.md#power-tests).
I used the [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the affiliated identity review's check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, in the finite tracial matrix amplifications.
I also checked the [field estimate](Yin_R_F0427_v1.md#finding), [strict flag](Yin_R_F0428_v1.md#finding), [ordinary elimination](Yin_R_F0421_v2.md#finding), [relative alignment](Yin_R_F0425_v3.md#finding) and [signed ratio](Yin_R_F0426_v2.md#finding) findings at their stated scopes.
The earlier [two-level](Yin_R_F0422_v1.md#finding), [constant comparison](Yin_R_F0422_v4.md#finding) and [regularization](Yin_R_F0422_v5.md#finding) reviews cover the indicated local arguments.
The zero-input numerator assumption of v5 plays no role in the new principal invertibility proof.
This review uses the supporting results at their checked scopes without re-auditing every antecedent proof or the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rational limits](../../claims/Yin_C_F0418_v6.md#statement) | Entire statement, free injectivity, exact events, both regularizations, moments, quantifiers and example. |
| [Finding](#finding) | [Generic inputs](../../claims/Yin_C_F0418_v6.md#generic) | Complete proof from the Gaussian witnesses and principal cutoff through the two basis changes and all limits. |
| [Finding](#finding) | [Large logarithms](../../claims/Yin_C_F0418_v6.md#loss) | Common sites, both clipped tails, rank, trace weights and bordered determinants. |
| [Finding](#finding) | [Last loss](../../claims/Yin_C_F0418_v6.md#comparison) | Pattern extraction, compact product patch, relative estimate, parity, conditioning and inverse comparison. |
| [Finding](#finding) | [Probability limits](../../claims/Yin_C_F0418_v6.md#limits) | Subtraction, weak modes, two scale choices, projective roots, conditional measures and potential equivalences. |
| [Finding](#finding) | [Independent arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Entry normalization, independence, (L-off) and (D-trunc). |
| [Finding](#finding) | [Projective roots](../../claims/Yin_C_F0418_v5.md#projective) | Root continuity, measurability, conditional means and reassignment at sufficiently large sizes. |
| [Finding](#finding) | [F0012, Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed realizations, normalized traces and denominator regimes only. |
| [Finding](#finding) | [Affiliated Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Free logarithmic class, products, weights and Brown formula. |
| [Finding](#finding) | [Gaussian substitution](../../claims/Yin_C_F0418_v5.md#generic) | Denominator witnesses and polynomial null sets only. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement) | Affine dichotomy and simultaneous finite-list Gaussian limits at a fixed level. |
| [Finding](#finding) | [Algebraic flag](../../claims/Yin_C_F0424_v1.md#flag) | Finite witness, two bases and uniform specialization off a finite set. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Active sets, compatible forms, signs and distances. |
| [Finding](#finding) | [Ordinary elimination](../../claims/Yin_C_F0417_v2.md#statement) | Arbitrary drift, ranges, reserved rows, spread and second-index conclusion. |
| [Finding](#finding) | [Singular logs](../../claims/Yin_C_F0418_v5.md#defect) | Positive-tail comparison and bordered minors with the new drift and principal cutoff. |
| [Finding](#finding) | [Surface of evaluations](../../claims/Yin_C_F0423_v1.md#curve) | Compact lifts, measurable choice and finite exceptional sets. |
| [Finding](#finding) | [Weak singular law](../../claims/Yin_C_F0397_v1.md#weak) | Fixed matrix amplifications and integrated bounded clips. |
| [Finding](#finding) | [Area estimate](../../claims/Yin_C_F0423_v1.md#statement) | Uniformity in branch, cardinality, coefficients and degree. |
| [Finding](#finding) | [First-index test](../../claims/Yin_C_F0417_v2.md#signed) | Separation on a compact patch with fixed active set. |
| [Finding](#finding) | [Basis and subsystem](../../claims/Yin_C_F0421_v3.md#basis) | One field choice, small shifts and rational invertibility. |
| [Finding](#finding) | [Signed ratio](../../claims/Yin_C_F0422_v2.md#statement) | Both parities, least singular bound and conditional area comparison for the fixed formula. |
| [Finding](#finding) | [Relative alignment](../../claims/Yin_C_F0421_v3.md#statement) | Positive lower probability, other variables, sign, upper bound and joint independence from the two levels. |
| [Finding](#finding) | [Inverse comparison](../../claims/Yin_C_F0421_v3.md#preparation) | Equation (5) on the second level with both eligible eliminations. |
| [Finding](#finding) | [Two levels](../../claims/Yin_C_F0418_v1.md#two) | Centered second moments, averaging, Laplacian and full mass. |
| [Finding](#finding) | [Input noise](../../claims/Yin_C_F0418_v5.md#noise) | Preservation of assumptions at arbitrary deterministic positive scales and approximation on success. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Bounded continuity for every finite disk exponent. |
| [Finding](#finding) | [Constant comparison](../../claims/Yin_C_F0418_v4.md#limits) | Both scalar equivalences including fractional moments. |
| [Finding](#finding) | [Site construction](../../claims/Yin_C_F0416_v1.md#visibility) | Independence from fixed coefficient bounds. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_F0398_v2.md#proof) | Inequality (7) on the largest positive logs for arbitrary square matrices. |
| [Finding](#finding) | [Affiliated rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Inversion, ring operations and multiplicativity in matrix corners. |
