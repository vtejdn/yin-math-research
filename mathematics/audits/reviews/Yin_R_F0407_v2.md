---
author: Yin
---

# Independent review of the affine Brown law with unrestricted diagonal outliers

## Finding

At 2026-12-15T16:52 UTC a separate Codex reviewer for Yin checked the complete argument of [F0403 v2](../../claims/Yin_C_F0403_v2.md#statement), including the two converses, against the inputs below.
The reviewer took no part in developing the proof and received the candidate, its mathematical inputs, the Task scope and applicable rules without development dialogue, defenses or prior findings.
The checked text explicitly retains centered strict upper entries in the converse and cites Theorem 2.7 directly for the Brown formula.
The argument establishes the stated conclusions with [F0416 v1](../../claims/Yin_C_F0416_v1.md#statement) as an input.
This review checks its use at scalar width and takes its estimates as given.
It supplies neither an independent proof review of that input nor a completion review of F0012.

### Elimination and probability estimates

The finite active sum obeys (1) under individual (D-trunc) by Cauchy–Schwarz on sites where all normalized diagonal entries have modulus at most one and by counting the remaining sites.
In (1) itself the exceptional fraction above one and the normalized squared sum below or at one both vanish in probability.
On a fixed annulus the tuple \((-c_\alpha/z)_\alpha\) lies in a compact set of nonzero scalar tuples, and the remaining scaled diagonal is bounded by \(1/z_0\).
The initial exceptional set depends only on independent diagonal data.
The choices in F0416 use no annulus bounds or level, so there is a single \(T\) for the polynomials below.
For \(-S/z\) the correction in F0416 is \(-K/z\).
Its two ranges lie in the sum of the incident color ranges by reflection, and revealing the permitted edges and auxiliary data determines it.
All principal inverses exist off a finite set of levels for each sample.
The exceptional case \(k>n/2\) has probability tending to zero.
The bounded log shift on the annulus preserves the excess estimate from index two, hence \(\log^-s_2(S)=o_{\mathbb P}(n)\).
In the collinear case the full resolvent bound leaves only a strip of vanishing area.

On a subsequence with positive lower probability of an exponentially small first singular value, the inverse approximation is needed only on \(O\times O\).
Both extensions have exactly the stated residuals by block multiplication.
The scalar spread test applies with slightly smaller exponents to absorb the annular constants, also for the transpose.
In the principal dimension test, reverse restoration exposes only edges to the remaining sites after their projection is fixed.
The projection trace supplies linearly many choices at each of linearly many steps, so the vanishing conditional row bound raised to that many steps absorbs the union over principal sets.
The diagonal size never enters the restored row.
For \(J\) of small ordinary coordinates the residual on \(B=J^c\) costs at most \(e^{-an}+n^3\sqrt n e^{-bn}\).
Projection at \(e^{-4vn}\) thus costs at most \(e^{-5vn}\), even with arbitrarily large coordinates on \(T\).
On \(J\) the projection error meets only cross entries, and the removed coordinates meet a block of norm at most \(n^3+1+R\).
The result contradicts the rectangle test at \(e^{-vn}\) on the spread coordinates, simultaneously over \(J\).
Decreasing the tolerances slowly gives (4) with deterministic bounds on the number of exceptional sites and the size of the errors.

### Original row laws and phase exclusion

For each fixed pivot the original complement, its own diagonal and the level are independent of that row's incident edges.
A common slowly decreasing cutoff in (L-off) leaves \(o(n^2)\) bad positions and then \(o(n)\) bad rows after thresholding.
F0402 controls the joint event of small value and failed tests uniformly in the remaining rows, so expectation and Markov suffice before intersecting with the random regular sites.
There is no conditioning on the selected block.
On those sites the leading inverse entries have modulus at least \(e^{an-o(n)}\), so all ratio errors used in F0403 v1 are \(e^{-an+o(n)}\).
For squared directions within \(e^{-an/12}\), the two noncollinear coefficients leave a difference bounded below by a constant times \(1/n\) after division by the changes.
For separated directions the two mixed inequalities give \(O(e^{-an/4})\) for the deleted cross entry.
The common third site exists after both orientations discard \(o(n)\) choices, and the pivot identity transfers this bound with only subexponential loss.
These checks give the claimed deleted diagonal estimate in all cases.

For \(t=(w_j/y_j)/(w_i/y_i)\) an allowed change first forces \(|t|=1+o(1)\).
The conditional discarded squared mass is \(o(1/n)\), so centering the fresh copy gives \(1-|\rho|^2+|t+\rho|^2=o(1)\) for each oriented pseudovariance.
One reference realization therefore fixes phases for the original laws, with \(o(n^2)\) bad pairs costing \(o(n)\) in squared Hilbert–Schmidt expectation.
A common good base site for each sample gives (5) and subexponential rescaling.

At \(m_0\) the second range of F0416 (7) has a fixed constant and the exponential residual is negligible against \(s_0\ge e^{-o(n)}\).
The cap then makes removal of another \(o(n)\) sites cost \(o(s_0^2)\) in squared mass.
After division by \(s\), the squared diagonal error is bounded by a fixed multiple of the truncated average in (1).
The clipped estimates apply to zero extensions on the retained sites and to the relative phase error of norm \(o(s)\).
The ordinary transpose gives \(2z\) in the sum, leaving the entire erased input in two families of columns and coordinate axes.
For each fixed erasure and rectangle the resulting space is determined without the tested edges.
Its dimension is at most \(13\theta_0 n\), chosen before the cap determines the positive fraction of large coordinates.
The rectangle test then permits a fixed approximation tolerance small enough for the clipped image error on retained rows, uniformly over the at most \(8^n\) set choices.
This contradicts the small residual and proves (3).

### Logarithms and passage to measures

Padding and the rank correction shift the singular-value counting functions by at most \(O(k)\).
Fixed-level convergence transfers by integration, and the negative clips can be removed by (3), the excess estimate and almost-everywhere finiteness of the free logarithm.
The top \(k\) positive logs differ from those of the correction by at most \(k\log 2+\sqrt k\|M_{O,O}\|_{\rm HS}=o_{\mathbb P}(n)\).
The remaining singular values are bounded termwise by the uncorrected list shifted by \(k\), whose normalized squared sum is tight.
This gives (6) without an upper bound on \(K\).

The bordered determinants are the entries of the exterior powers times \((-1)^r\det H\), including \(r=0\).
The maximum norm uses the singular values above one, and the log of the dimension factor is \(o_{\mathbb P}(n)\) by \(k=o_{\mathbb P}(n)\).
The leading coefficient of \(\det H\) ensures \(b_n\ge0\), also for the empty block.
For a maximizing polynomial the root estimate costs \(O_{p,R}(k)\) in disk norm since \(\log(1+|a|)-\log^+|a|\le\log 2\).
The upper coefficient estimate on the unit circle is uniform because all bordered error blocks have squared Hilbert–Schmidt norm at most \(\|X^\circ\|_{\rm HS}^2+k\).
The perturbation bound at \(2k\) or fewer indices therefore gives \(b_n\le d_n+o_{\mathbb P}(1)\).

Shrinking the inner disk removes arbitrarily little probability.
The uniform centered kernel bounds give tightness of \(\ell(\mu_n)-b_n\) at the independent level and hence tight disk \(L^{2p}\) bounds.
Vanishing exceedance area in probability then gives the claimed \(L^p\) convergence.
The distributional Laplacian and full limiting mass give weak convergence, and bounded tests give the mean law.
Continuity of the centered kernel gives uniformly bounded norm errors converging in probability, hence all the asserted positive moments.
Subtraction recovers the scalar limit and the one-disk criterion.
An affine change of variable adds the same log scale on both sides and keeps the offset of the original linear form.
Under the raw second moment bound the earlier diagonal log assumption follows by Cauchy–Schwarz and Markov, giving the stated additional conclusions.

### Escaping mass and necessity

Both proofs of (8) require only the stated second moments from the centered off-diagonal entries.
In the first class the two changes to diagonal matrices cost \(o_{\mathbb P}(n)\) on the top \(h=o_{\mathbb P}(n)\) logs by the same perturbation estimate, even for a sample-dependent rotation.
Subtracting \(h\log K_0\) suffices.
In the second class the moderate logs cost at most five times the truncated sum and the matched displacements above \(n^5\) cost \(O(n^{-2})\) per site in log scale.
Adding the bounded part under weak convergence gives the offset equality.
For necessity the unclipped exterior inequality allows subtraction of exactly the escaping log sum.
For fixed \(\epsilon\), diagonal insertion below modulus one costs at most the square root of (1)'s average divided by \(\epsilon\).
Above one the excess over \(d_n\) costs at most \(h\log(1+1/\epsilon)/n\).
The bounded test and lower bound \(\log\epsilon\) on the zero-diagonal statistic allow expectations by restricting to events of vanishing error.
The resulting \(\liminf_n\mathbb E F_\epsilon(X^\circ)\ge-1/2\) for every fixed \(\epsilon\) contradicts the strict deficit on a failing subsequence for sufficiently small fixed \(\epsilon\).
No expectation of an outlier log is used.

### Source scope

I checked the [HS07 author edition](../../literature/pdf/HS07--author.pdf#page=8), pp. 1, 3 and 7–8, including Definition 2.1 and Theorem 2.7, equations (2.15)–(2.17).
The bounded free sum belongs to the determinant class under the normalized faithful trace.
The potential identity and finite positive log moment give local integrability by the centered kernel estimate.
The Brown measure has compact support, so the fixed upper clip can in particular be chosen beyond that support.
I accept this theorem as an established input without rechecking its source proof.
The other interfaces below use the specified project arguments at their stated scopes.
I found no further source obligation in the new deductions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0403_v2.md#statement) | Centered arrays, combined truncation, weak and mean laws, potential offset, criterion and moments. |
| [Finding](#finding) | [Two subclasses](../../claims/Yin_C_F0403_v2.md#converse) | Both diagonal formulas, necessity and additional moment regime. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0403_v2.md#proof) | Entire proof through the converse, including the annular Schur reduction and collinear case. |
| [Finding](#finding) | [Extensions](../../claims/Yin_C_F0403_v2.md#gaps) | Ordinary coordinates, both orientations and unrestricted extensions. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_F0403_v2.md#phase) | Original row tests, deterministic phases and erasure contradiction. |
| [Finding](#finding) | [Minors](../../claims/Yin_C_F0403_v2.md#minors) | Singular tails, exterior powers, coefficients and disk estimates. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0403_v2.md#limits) | Random level, local norms, weak convergence and centered moments. |
| [Finding](#finding) | [Outliers](../../claims/Yin_C_F0403_v2.md#outliers) | Both bounds without Lindeberg and regularized converse. |
| [Finding](#finding) | [Model](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, within-size independence and truncations. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0416_v1.md#statement) | Hypotheses and application of the scalar excess and spread estimates, taken as input. |
| [Finding](#finding) | [Choice](../../claims/Yin_C_F0416_v1.md#choice) | Same level-independent set for every fixed annulus. |
| [Finding](#finding) | [Cap](../../claims/Yin_C_F0416_v1.md#visibility) | Second range of (7) at fixed positive fraction. |
| [Finding](#finding) | [Rectangles](../../claims/Yin_C_F0401_v1.md#linear) | Uniform spaces, conditioning and union bounds. |
| [Finding](#finding) | [Principal tests](../../claims/Yin_C_F0401_v1.md#gaps) | Dimension estimate with frozen diagonals. |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_F0401_v1.md#skew) | Clipped phase matrix, erased rows and final test. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_F0402_v1.md#statement) | Uniform quadratic estimates on raw rows. |
| [Finding](#finding) | [Row](../../claims/Yin_C_F0403_v1.md#row) | Pivot changes and reflected mixed terms. |
| [Finding](#finding) | [Orientations](../../claims/Yin_C_F0403_v1.md#diagonal) | Both diameter cases and minor identities. |
| [Finding](#finding) | [Pseudovariances](../../claims/Yin_C_F0403_v1.md#phase) | Reference realization and relative phases. |
| [Finding](#finding) | [Moment regime](../../claims/Yin_C_F0403_v1.md#statement) | Application under bounded average raw diagonal second moments. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_F0398_v2.md#proof) | Log sums and connected disk matching. |
| [Finding](#finding) | [Schur triangles](../../claims/Yin_C_F0398_v2.md#compression) | Strict upper bound after rotation. |
| [Finding](#finding) | [Singular law](../../claims/Yin_C_F0397_v1.md#weak) | Zero diagonals and rank comparison. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0397_v1.md#proof) | Single-entry cost and directed comparison at zero. |
| [Finding](#finding) | [Deficit](../../claims/Yin_C_F0397_v1.md#volume) | Failing active color and order of limits. |
| [Finding](#finding) | [Exterior inequality](../../claims/Yin_C_F0397_v1.md#test) | One factor before upper clipping and free log at zero. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform local norms and continuity. |
| [Finding](#finding) | [Brown formula](../../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7 in the author edition, statement and applicability. |
