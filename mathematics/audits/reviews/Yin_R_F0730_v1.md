---
author: Yin
---

# Independent review of the common phase theorem with one diagonal shift

## Finding

At 2026-12-27T09:49 UTC I independently checked the full statement and argument of [Yin_C_F0726_v1](../../claims/Yin_C_F0726_v1.md#statement) for Yin, including the conventions between the physical substitution and the limit.
I was an isolated agent outside development of the proof.
I received the fixed candidate, its specified mathematical inputs and the review instructions, with no development discussion, author defenses or prior review conclusions.
I checked the cited results at their uses and treated unchanged established arguments behind those results as inputs.

**Verdict.** The proof supports the stated conclusion.
I found no unresolved mathematical step or required repair.
The result permits noiseless strict layers and requires a common upper line per letter and size after the allowed conjugation, and a single value per letter covering all but a vanishing fraction of diagonal sites in probability.
It gives weak convergence in probability and of the means, with the stated centered local norm and moment limits for the actual Moore–Penrose samples.
It leaves the unrestricted and almost sure questions of Axis B open at this scope.

### Rank and interpolation

The padded identity gives a one-dimensional common noise kernel \(K\) in the dual input.
Indeed every positive generator is a terminal times a noise, with bounded list coefficients, while evaluation on the empty word is separate.
This yields a uniform lower bound for the joint stack on \(K^\perp\).
The inverse substitution bounds \(D\) below on \(K\), and the list coisometry preserves cyclicity at a dimension-preserving limit.
Consequently \(DK\) remains a line, and every positive terminal annihilates it by the identity for \(F_{ac}N_0\).
If the dual output has dimension one the projected noise test is vacuous.

In (4) the limiting order distribution has no atoms.
This permits passage through the two order cuts and makes the deleted intervals negligible.
For almost every point, each basic neighborhood of its plane and label has positive mass on both sides, since the restricted order distribution assigns zero mass to either extreme.
Testing the kernel of the integrated covariance and then approximating the given plane therefore recovers its own noise images with both signs.
Counting first above fixed positive thresholds bounds the integral of the limiting rank from above if (4) fails.

The pointwise rank is at least \(\dim(E\cap V)\ge\dim E-\mathbf1_I\).
Equality in the integrated bound forces equality at both steps almost everywhere.
On an observed site a nonzero intersection with \(\ker b\) gives strict gain by cyclicity, even after adding the dimension read in the observation coordinate.
With injective observation on the plane, any nonzero horizontal noise would give strict gain too.
Thus the observed range has zero horizontal intersection.
The observations on the left force every plus image from almost every source plane to vanish, and those on the right force every minus image to vanish.
Each such source plane's whole \(V\)-projection lies in \(K\), while equality forces a vector with last coordinate one.
The drift of this vector would lie in \(D(E\cap V)\subset DK\), impossible for \(u_0\perp DK\) of norm one.
This argument gives a margin independent of the later coordinate cap.

Failure of (3) leaves at least \(\gamma n/2\) dimensions after annihilating the added rows.
The sphere fourth moment bound on this subspace permits the cap outside the small set \(F\) without either separate stack being injective.
The cell construction then gives \(\mu\ge 1/(2M^2)\).
The extra Gaussian covariance contributes \(|I|-\lfloor2\gamma n\rfloor\) eigenvalues at the reduced threshold, leaving at least \(6\gamma n\) excess before the projection costs.
The old plane images must include their Gaussian components.
The squared Hilbert–Schmidt cost of the old Gaussian component after projection is at most the squared operator norm times \(\operatorname{Tr}(\mathcal P_R\pi_{\rm Gauss})\).
It is therefore paid by the added covariance at fixed \(M\).
The local cost \(O(n/k)\) and the small cells' cost \(O_k(\kappa n)\) can be reduced in that order.
The remaining projected noise trace is bounded below by a positive multiple of \(n\).
The fresh Gaussian columns have scaled covariance \(\|w\|^2 I_m\), with \(\|w\|^2\ge\sigma\mu-O_k(\epsilon')\) by tracing the cell inequalities.
Their independence from the old columns and the real rectangle permits the same projected Gaussian lower tail test.
The net for \(u_0\) has fixed size at fixed accuracy because the rescaled full input is bounded.
The common truncation and norm events enter as implications on the original samples, so the fresh laws are preserved.

For (5), restriction costs \(O_d(|U|+|T|)+o(n)\) rows and columns.
The additional old values on \(U\), sparse translations and exposed ranges fit within the rank margin at the specified small fractions.
For the selected direction \(u\) the linear correction using \(u_0\) converts to one using \(u\) by subtracting an input in \(K\) at each source.
There is no observed row there and no noise detects this change.
Hence the potentially large component in \(DK\) costs no precision.
The maximum minor of the left singular frame costs at most \(O(n)\) in inverse norm, so the scalar corrections are below \(e^{-40h}\).
The selected equations remain independent on the combined old and fresh coordinates because the correcting columns are combinations of those columns.
With \(p\) old variables and \(k'\) such equations, pivoting leaves \(p+r|I|-k'\) free variables, including unsolved fresh coordinates.
Neither the pivot nor the list lift needs a bounded inverse.

The two counts in (2) survive dimension drops and the choice of a designated vector by strict diagonal dominance on \(q+1\) nonadjacent sites.
At exponent \(8h\) the weighted interpolation tolerates \(e^{-32h}\), and its half-exponent concentration ratio tends to zero.
The uniform table permits a different list at each witness.
Separated words then have normalized off-diagonal entries at most \(e^{-cnh}\).
Only the list variables require conjugates in the polynomial count.
The gap \(\gamma n\) in the old variables beats the loss \(3\delta rn\) before taking the degree large and then the column fraction small.
The fixed sets and menus expose only old data and cost a fixed exponential.
In particular the argument does not condition the rectangle on either the rank estimate or the success of the omission rule.

### End intervals and the common omission

Padding by copies of \(e\) after a retained occurrence supplies enough positive letters for both tests.
The two block scalars of a sign switch have product one, so (6) holds also at coincident phases.
It places an opposite sign sufficiently early for a positive terminal in each test.
For a final plus the first observations lie above the initial interval and the second ones inside it.
The reversed order gives the minus test.
This gives exactly the signs retained in (10), and the \(\sqrt n\) observation costs are absorbed in (7).

For (8) two increasing paths without a singleton colored edge must agree, yielding \(a^{k+1}/(k+1)!\) including \(k=0\).
The loss in one variance contributes \(o(n)\) before normalization.
For two walks contributing to covariance the shared edge makes their union connected, giving \(O(1/n)\) after normalization by \(n^2\).
The finite Gram matrix and fourth moment bounds give a linear singular count uniformly on the coefficient sphere.
Truncation deletes \(o(n)\) entries in probability, and after splitting off an arbitrarily small rank fraction the centering perturbations give norm \(o(1)\) in each fixed product.
Thus the count holds for the original triangles.
In (9) the matrix for correcting the fresh scalars is exactly this polynomial, with the other columns and \(D_F\) consuming only \(O(m)+o(n)\) parameters.

In (11) a minus substitution converts the drift into a diagonal Kronecker term and same-site minus terms.
The lower triangle and the latter terms are controlled on the left.
A repeated appended plus can be switched at the last occurrence in both terms of (6), and its exterior term is kept before stopping.
Hence the longest exterior prefix has length \(g\).
For a desired terminal, the last off-diagonal inverse block gives a root with zero Kronecker term.
If none occurs, the preceding minus gives a controlled root.
The prescribed diagonal blocks after the root follow a unique color path with no internal repeat, so its exterior coefficient cannot cancel against another contribution to the same pair \(w,j\).
The reflected argument uses lower products and the plus substitution.

The switched child can have one more triangle than an exterior prefix.
It is included in \(U_w X_{j,A_L,A_L,\pm}\mathbb C^{F\cap A_L}\) even for \(|w|=g\).
The arbitrary corrections on omitted rows and the exterior omitted columns are also included, and the sparse forces miss both intervals.
The spaces are nested, so at the first crossing the Gaussian combination on one end has at least \(m/(2K_*)\) distinct coefficients with variance at least one.
A fixed positive fraction exceed \(1/2\) with probability bounded below, while the mean squared output is \(O(m e^{-140h})\), contradicting (9).
Thus a single omission uses only the reserved records and independent specifications.
At each recovery step at most \(D_*(l-1)<|R|/2\) sites remain, yielding the claimed exponent after \(O(\log n)\) steps.
Interior rows see only the recovered signs from the ends, which gives the terminal force bound as well.

### Responses and the physical limit

Projection off \(\mathcal E|_{O_1}\) suffices for both sparse tests.
For the operator estimate the first application determines the coefficients on \(Hp\) by a minor of stretch at least \(\binom n{k+1}^{-1/2}\).
The second uses those coefficients on all ordinary sites because the actual input vanishes off \(O_1\) modulo translations.
For identity drives the left drift inclusion gives (13) with a sign depending on the row.
The left and right intervals supply minus and plus columns respectively on every middle row.
After dropping sparse functionals each chosen sign still has at least \(\lambda_0 n/2\) witnesses in its interval.
This gives containment of all target images in the joint span.
Normalized corrections on a failing target therefore leave the complementary equations exact.
Removing the two intervals from the rows costs at most \(2D'\lambda_0 n+O(1)\) in the count with discarded inputs retained.
Each corrected site saves at least one variable.
The fixed failing fraction and degree precede the choice of \(\lambda_0\), which precedes the smaller observation tolerance.
The required marks are on distinct old edges, so summing the reverse weights costs at most \(n^2 C(b_n/n)/(n b_n)=C\) per selected row.

The larger phase component has modulus at least \(1/\sqrt2\).
The bounded sum and difference conversions work even when the other component vanishes.
Each single direction has simultaneous substitutions by the two nonempty determinant open sets at a common order.
The repeated marker construction requires invertibility only between the selected active corners.
In particular \(K\in\mathscr F\), \(R,\Phi(L)\in\mathscr I\) and \(Hp\in\mathscr F\) follow from the selected corner identities.
With \(\rho_j=\bar\chi_j/\chi_j\), the repeated reverse block supplies \(\rho_j^{-2}\), so multiplication by \(\rho_j\) gives precisely the two resolvent weights.
The two leaf constraints use old data.
No independence between the signed components of a single letter enters these steps.

On a further diagonal path the modal values tend to zero since their frequencies tend to one and the truncated averages vanish.
The exceptional axes cost \(o(n)\) rank in the extended nullity test.
The physical inverse retains every actual diagonal value.
The middle cuts miss the reserved intervals and exposing the omitted columns fixes availability before either product of retained marks.
The common width argument applies to the actual bordered inverses.
The represented primary rows and the subsequent operator estimate require only \(O_1\), and their costs and the prescription cost are \(e^{o(n/(\log n)^6)}\).
This gives the required single-probe implication on the initial balls at a prescribed level, including zero polynomial norm.

Integrating bounded pointwise failure probabilities precedes the final almost sure subsequence selection.
The common real compression removes the two kernel images, exceptional axes and ordinary exclusions independently of level.
The retained ordered triangles transpose into one another with the shifted drift, and the original individual spaces and complementary constant square allow noiseless layers.
The empty active corner uses the existing empty comparison.
The two rank reductions give logarithmic cost \(o(n)\), so the area comparison has only a common additive scalar.
Centering removes it and the distributional Laplacian uses the normalization \(2\pi m\).
Uniform disk bounds for the centered kernel give all positive finite error moments, and bounded continuous tests give the means.
All final probability statements concern single-size laws, allowing arbitrary coupling across sizes.

**Source scope.** The fixed inputs below supply the non-elementary steps used here.
I found no missing source at the reviewed interfaces.
This finding does not re-audit the underlying literature, certify priority or establish completion of the full Task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common phase theorem](../../claims/Yin_C_F0726_v1.md#statement) | All hypotheses, normalizations, modes and moments of convergence. |
| [Finding](#finding) | [Full proof](../../claims/Yin_C_F0726_v1.md#argument) | Entire proof from ordered equations through conditional subsequences. |
| [Finding](#finding) | [Ordered system](../../claims/Yin_C_F0726_v1.md#scope) | Through products, interior observations, prescribed choices and error norm. |
| [Finding](#finding) | [Rectangular interpolation](../../claims/Yin_C_F0726_v1.md#interpolation) | Adaptive lists, pivot correction and polynomial degree count. |
| [Finding](#finding) | [Augmented source rank](../../claims/Yin_C_F0726_v1.md#transfer) | Uniform covariance margin, Gaussian augmentation, projection and coupling. |
| [Finding](#finding) | [Two ordered tests](../../claims/Yin_C_F0726_v1.md#most) | Source correction modulo the noise kernel and recovery of both signs. |
| [Finding](#finding) | [End polynomial](../../claims/Yin_C_F0726_v1.md#polynomial) | Uniform singular count and the independent exterior test. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0726_v1.md#ends) | Both substitutions, branch termination and coefficient isolation. |
| [Finding](#finding) | [Common omission](../../claims/Yin_C_F0726_v1.md#omission) | Nested spaces, crossing, halving and schedules. |
| [Finding](#finding) | [Interior forcing](../../claims/Yin_C_F0726_v1.md#uses) | Sparse and identity drives, two-interval prescription and reverse weights. |
| [Finding](#finding) | [Physical substitutions](../../claims/Yin_C_F0726_v1.md#application) | Signed conversions, active corners and resolvent phases. |
| [Finding](#finding) | [Substitution orders](../../claims/Yin_C_F0726_v1.md#orders) | Amplification and the projection of the padded terminal list. |
| [Finding](#finding) | [One shift and limit](../../claims/Yin_C_F0726_v1.md#limit) | Conditional paths, sampling, derivative bound and common real compression. |
| [Finding](#finding) | [Reference theorem](../../claims/Yin_C_F0722_v1.md#statement) | Real-line model, fixed affine realization and output conventions only. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation question and matrix trace normalization. |
| [Finding](#finding) | [Array conventions](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, variance, (L-off) and (D-trunc) as defined for the reference model. |
| [Finding](#finding) | [Ordered equations](../../claims/Yin_C_F0718_v1.md#statement) | Equation (2), prescribed data and menus without directional identities. |
| [Finding](#finding) | [Array law](../../claims/Yin_C_F0717_v1.md#statement) | Symmetric real pairs and full independent records. |
| [Finding](#finding) | [Finite products](../../claims/Yin_C_F0695_v1.md#lists) | Left and right drift conversions and bounded through lists. |
| [Finding](#finding) | [Row probabilities](../../claims/Yin_C_F0626_v1.md#fresh) | Two directional counts on the projected span. |
| [Finding](#finding) | [Cardinal polynomials](../../claims/Yin_C_F0626_v1.md#weights) | Correction radius and polynomial dependence on the evaluation point. |
| [Finding](#finding) | [Logarithmic precision](../../claims/Yin_C_F0626_v1.md#precision) | Half-exponent small radius and exponential rank comparisons. |
| [Finding](#finding) | [Uniform tables](../../claims/Yin_C_F0626_v1.md#adaptive) | Choice of column fraction before count fraction and data-dependent lists. |
| [Finding](#finding) | [Polynomial ranks](../../claims/Yin_C_F0696_v1.md#interpolation) | Degree bounds and logarithmic upper and lower counts. |
| [Finding](#finding) | [Scalar summand](../../claims/Yin_C_F0706_v1.md#lists) | Separation of the identity from positive words. |
| [Finding](#finding) | [Dual substitution](../../claims/Yin_C_F0695_v1.md#orbit) | Uniform inverse and cyclic observation in the closure. |
| [Finding](#finding) | [Interval covariances](../../claims/Yin_C_F0717_v1.md#argument) | Ordered noise images on different intervals in (5). |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0717_v1.md#old) | Projected drift comparison and exceptional ranks with Gaussian rows. |
| [Finding](#finding) | [Independent columns](../../claims/Yin_C_F0717_v1.md#cross) | Projected real Gaussian comparison and simultaneous sets. |
| [Finding](#finding) | [Cell planes](../../claims/Yin_C_F0717_v1.md#planes) | Mass, gap, group selection and net sizes. |
| [Finding](#finding) | [Row equations](../../claims/Yin_C_F0695_v1.md#first) | Dual coordinates and copies of the translation spaces. |
| [Finding](#finding) | [Prediction menus](../../claims/Yin_C_F0716_v1.md#menus) | Fixed exposed centers and fresh rectangle independence. |
| [Finding](#finding) | [Substitution ratios](../../claims/Yin_C_F0653_v1.md#flip) | Bounded inverse block conversions and retention of a final noise. |
| [Finding](#finding) | [Exterior witnesses](../../claims/Yin_C_F0419_v1.md#exterior) | Crossing and Gaussian combination on nested supports. |
| [Finding](#finding) | [Identity drives](../../claims/Yin_C_F0695_v1.md#drives) | Support projection and scalar coefficient recovery. |
| [Finding](#finding) | [Sparse minor](../../claims/Yin_C_F0695_v1.md#operator) | Codimension and the second application to arbitrary columns. |
| [Finding](#finding) | [Ordered estimate](../../claims/Yin_C_F0718_v1.md#operator) | Form of (5) with output restricted to the interior. |
| [Finding](#finding) | [Response hypotheses](../../claims/Yin_C_F0718_v1.md#responses) | Axis count, nullity, old extra rows and supports. |
| [Finding](#finding) | [Response count](../../claims/Yin_C_F0718_v1.md#buffer) | Exact complementary equations and two omitted intervals. |
| [Finding](#finding) | [Failing targets](../../claims/Yin_C_F0696_v1.md#correction) | Separating row normalization and savings per changed site. |
| [Finding](#finding) | [Reverse distribution](../../claims/Yin_C_F0718_v1.md#reverse) | Weights of distinct required old marks. |
| [Finding](#finding) | [Physical equations](../../claims/Yin_C_F0707_v1.md#observations) | Actual source insertions, transpose and compressed inverse. |
| [Finding](#finding) | [Signed reference](../../claims/Yin_C_F0709_v1.md#reference) | Weighted channel coordinates and the larger component. |
| [Finding](#finding) | [Oblique direction](../../claims/Yin_C_F0711_v1.md#reference) | Repeated marker and bounded active inverse. |
| [Finding](#finding) | [Corner identities](../../claims/Yin_C_F0707_v1.md#directions) | Products and force memberships in (5)–(7). |
| [Finding](#finding) | [Unbordered nullity](../../claims/Yin_C_F0698_v1.md#preparation) | Triangular layers and sublinear rank changes. |
| [Finding](#finding) | [Resolvent identities](../../claims/Yin_C_F0711_v1.md#phase) | Primary and secondary weights in both orders. |
| [Finding](#finding) | [One level](../../claims/Yin_C_F0720_v1.md#derivative) | Full primary rows, operator implication and initial balls. |
| [Finding](#finding) | [One-sided example](../../claims/Yin_C_F0714_v1.md#sparse) | Comparison only with the absent direction of the triangular example. |
| [Finding](#finding) | [Conditional subsequences](../../claims/Yin_C_F0722_v1.md#diagonal) | Diagonal conditioning preserving single-size strict upper laws. |
| [Finding](#finding) | [Shifted coordinates](../../claims/Yin_C_F0722_v1.md#coefficients) | Selector and ordered coefficients at one common shift. |
| [Finding](#finding) | [Paired directions](../../claims/Yin_C_F0722_v1.md#algebra) | Full lists, repeated marker and whole-direction flip. |
| [Finding](#finding) | [Two cuts](../../claims/Yin_C_F0722_v1.md#sites) | Actual border width, availability and exposure. |
| [Finding](#finding) | [Alternative member](../../claims/Yin_C_F0722_v1.md#prescription) | Primary drives, common target and both zero leaf equations. |
| [Finding](#finding) | [Positive section](../../claims/Yin_C_F0722_v1.md#point) | Pointwise selection and single-probe derivative argument. |
| [Finding](#finding) | [Volume and area](../../claims/Yin_C_F0722_v1.md#limit) | Integrated error, two rank reductions and centered convergence. |
| [Finding](#finding) | [General strict layers](../../claims/Yin_C_F0703_v2.md#limit) | Common compression, constant complement and final normalization. |
