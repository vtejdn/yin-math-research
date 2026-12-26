---
author: Yin
---

# Independent review of joint polynomial observations for a pencil and its transpose

## Finding

At 2026-12-26T06:13 UTC I found the full [statement](../../claims/Yin_C_F0561_v1.md#statement) and [argument](../../claims/Yin_C_F0561_v1.md#argument) of Yin_C_F0561_v1 supported, with no outstanding proof gap in the stated scope.
I reviewed the revision identified by the [candidate decision](../../claims/Yin_C_F0561_v1.md#decision-joint-candidate) of 2026-12-26T06:10 UTC.
I was a separate agent outside proof development.
My isolated review used only the fixed candidate, the mathematical inputs identified below, the applicable rules and the review instructions.
I received no proposer discussion, defense or earlier review conclusions.
I checked the complete new argument and the uses of the fixed dependencies, without undertaking a recursive review of their antecedents.

The conclusion requires separation from every compatible pattern for both possible common transpose signs.
It allows arbitrary coupling across sizes and any two range corrections, including dependent choices made from the data.
The exceptional sites may depend on the frames and polynomial.
This finding covers the stated deterministic subsequences and the area conclusion.
It gives neither a converse nor a completion finding for the planar convergence problem.

### Common erasure and conditioning

The ordinary recurrence only needs representation of each correction on the output side.
On the common erased set the exterior index \(r=\lfloor m/3\rfloor\) lies above the shrinking cutoff for each fixed sufficiently small \(\theta\), with \(m+2k\le 4r\) eventually.
The two lists of large norms exclude at most \(2(r-1)<m\) of the additional sites.
For a remaining site \(i\) and a common small erased site \(l\), minimality gives a lower bound of one on the **product** of the two swap determinant ratios.
The individual exponential upper bounds therefore give
\[
 \sum_{\pm}\|Y_i^\pm\|_{\rm HS}^2\le\sum_{\pm}\|Y_l^\pm\|_{\rm HS}^2 .
\]
Neither individual determinant needs to be minimal.
The two separate rectangular estimates allow arbitrary erased inputs and give positive covariance margins independent of the later choice of site cap.
With that cap fixed, the ordinary diagonal term tends to zero in norm by the truncated diagonal estimate.
Deleting the erased entries leaves precisely the allowed types of residuals in (4).

For fixed sets and dictionary entry, the residual spaces restricted to \(I\) use only old columns on \(I\), since \(F\subset I\).
The fresh edges for different rows are disjoint even though each edge contributes to both orientations.
The coupling therefore applies to the joint real vector, including a singular real covariance.
For a cross center within \(cs\), the covariance change is \(O(cs)\) by the total squared norm bound.
If (7) fails for every allowed erasure, the projected real Gaussian covariance has trace at least \(s\epsilon n/2\) and norm \(O(s)\).
In real dimension at most \(2pn\) this gives at least \(c_\epsilon n\) eigenvalues above \(c_\epsilon s\).
The squared Gaussian lower tail at radius \(O_\epsilon(cs\sqrt n)\) thus has probability at most \((C_\epsilon c\sqrt{s})^{c'_\epsilon n}\) for small \(s\), after absorbing the deterministic tolerances.
The log cost for the cross net divided by \(n\) tends to zero as \(s\) decreases.
For fixed \(\epsilon\) and fixed widths, the cap affects how late the row comparison and sampling work, while the preceding rate and net bound are independent of the cap.
Erasing comparison failures and leakage is legitimate because every possible erasure is included in the union bound with the old inputs fixed.
The Gaussian law is never conditioned on an adaptive choice.

### The two limiting kernels and the drift

In (8) the truncation is on the scale of \(W_{j,il}\).
The slow cutoff permitted by (L-off) makes the mean number of discarded pairs \(o(n)\).
Concentration at every fixed fraction gives the rank bound almost surely.
The second moment comparison with the untruncated sum follows by Cauchy–Schwarz even if truncation introduces a mean.
Grouping the two orders of each pair preserves independence between groups, and the exponent of order \(n/a_n^2\) dominates the projection nets at each fixed accuracy.
Thus (8) can be used on projections chosen from the entire matrix.

For the first spectral cutoff, the limiting range of \(N\) lies in \(\ker Q\) by the norm bound on \(Q_iN_i\).
Taking continuity levels first gives convergence of the mean rank to the mean nullity, hence equality of these spaces almost surely in the limiting site law.
The second cutoff needs the same rank argument **and** control on the particular input vectors.
The two approximation weights in the dictionary have bounded total mass, so sampling \(O(\log n)\) indices gives one list with both errors tending to zero.
For the cutoff \(t\) of \(H_l'\), the bound
\[
 \sum_l\|(I-E_l)y_l\|^2
 \le t^{-1}\sum_l y_l^* H_l' y_l
\]
goes to zero by choosing \(t\) slowly, while the unweighted approximation gives the required limiting kernel by the continuity level argument.
This choice still belongs to the deterministic dictionary of log size \(O((\log n)^2)\).
For each fixed cap and finite list of tests one can choose a failing size arbitrarily late under the negation of (5).
Each fixed test then holds eventually along the selected sequence, allowing a second diagonal choice of decreasing \(\epsilon,s\) after the two spectral cutoffs.
This uses no uniform rate of Lindeberg decay.

The dimension loss outside the old image is \(o(n)\) along this choice.
The trace bound in (11) forces the limiting diagonal contraction \(C\) to have range in \(N\), so \(\|\Pi(I-N)\|_{\rm HS}^2=o(n)\).
By (8) and (10) the squared Hilbert–Schmidt norm of \(NX^cE\) is \(o(n)\).
Restriction commutes with the site projections.
After a rank \(r_n=o(n)\) change to the bounded low singular part, the first \(r_n\) squared singular values cost \(O(r_n)\) and the remaining sum is bounded by the previous one by interlacing.
Hence \(\Pi X^{\rm low}E\) has squared norm \(o(n)\) by splitting through \(N\) and \(I-N\).
Annihilation of the old image and the high left singular spaces gives the same estimate for \(\Pi DE\).
In the limit \(\operatorname{Tr}(CDED^*)=0\) almost surely, which supplies the additional orthogonality to \(DE\) in (12), also for singular drift.

### Graphs, phases and polynomial constraints

The two positive diagonal margins of \(Q\) make both coordinate projections injective on its kernel with bounded inverses on their images.
The upper corner of \(H\) is constant across the limiting sites by the unit second moments, so the first projection of its range is exactly the fixed noise image \(\mathcal U\).
The kernel of \(x\mapsto P_E D^*x\) on \(N\) is \(N\cap(DE)^\perp\).
Thus (13) gives a nonnegative dimension difference whose expectation is nonpositive by (12).
Equality in amplified adjoint expansion forces \(N_+=\mathbb C^q\otimes V_i\).
Its noise images alone span it, forcing \(N_+=\mathcal U=U\) almost surely, with \(U\ne0\) by the mean rank bound.
The dimension of \(K+D^*N\) is then already attained by the first projection of \(K\), giving the two graphs and \(D^*N\subseteq K\).

The inverse of the upper corner on \(U\) gives a uniformly bounded lift through \(H\).
Compact approximation of the two graphs consequently gives vanishing average squared projection errors.
In (10) these errors stay negligible because the auxiliary second moments are one and the graph maps are bounded.
The first components remain in \(U\), so distance to the second graph controls its defining equation.
The first graph has a positive mean squared map norm by comparability of both coordinates, allowing one fixed copy block on a subsequence.
For the adjoints of that pair of blocks put \(X=A_jT_l'\) and \(Y=H_i'A_j^{\mathsf T}\).
The residual after taking adjoints in (14) has second moment
\[
 \mathbb E\|\xi X-\bar\xi Y\|_{\rm HS}^2
 =\|X-\bar\rho_{il,j}Y\|_{\rm HS}^2+
 (1-|\rho_{il,j}|^2)\|Y\|_{\rm HS}^2 .
\]
This agrees with the site test in both order and conjugation.
For a fixed tuple each incompatible pattern has strictly positive coefficient residual, and (1) bounds the phase distance away from zero on every compatible pattern.
Since there are only finitely many signs, the site test gives a contradiction even when no pattern is compatible.

The two invertible column substitutions lose at most \(e^{O_d(b^2)}\) in coefficient normalization.
Moving the selected input blocks to zeros of one polynomial imposes one constraint per block regardless of any output erasure.
The difference between output and constrained parameter dimensions is at least
\[
 \lfloor\eta n/2\rfloor-p\big((2g+1)|F|+\beta n+3\tau n\big),
\]
up to bounded rounding, hence at least \(\eta n/4\) for the stated choices and small \(\tau\).
The old map is complex linear in the inputs even on the transposed summand.
After division by \(\sqrt s\), the retained complex covariances have a fixed positive lower bound and the relative tube radius is \(O_\tau(c\sqrt s)\).
The arbitrary exponential rate of the volume bound therefore pays for the sets and nets without a real rank assumption.
Finally the two corrections can be eliminated separately by distance to their respective restricted ranges.
The remaining frames and common coefficient sphere give measurable tests by compact minimization.
For each sign the finite linear system for the pair of maps has constant generic rank off finitely many base points.
This gives the same separation condition on the regular sheets, and Fubini followed by bounded convergence gives vanishing exceptional area without pointwise uniformity over the region.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0561_v1.md#statement) | Both orientations, all fixed widths and degrees, arbitrary allowed corrections, separation, subsequences and area. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0561_v1.md#argument) | Whole proof including the common erasure, joint covariance and residual representation. |
| [Finding](#finding) | [Fresh rows](../../claims/Yin_C_F0561_v1.md#fresh) | Conditional comparison, projections, erasure choices, net costs and sampling. |
| [Finding](#finding) | [Old entries](../../claims/Yin_C_F0561_v1.md#old) | Truncation, rank and uniform concentration in (8). |
| [Finding](#finding) | [Dictionary](../../claims/Yin_C_F0561_v1.md#dictionary) | Failing sequences, both limiting kernels and weighted approximation. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_F0561_v1.md#trace) | Dimension loss, low singular parts and drift in (11)–(12). |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_F0561_v1.md#graph) | Equality, fixed copy space, graph approximations and the signed obstruction. |
| [Finding](#finding) | [Polynomial conclusion](../../claims/Yin_C_F0561_v1.md#polynomial) | Simultaneous tests, dimension and probability bounds, and area. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the application only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off), (D-trunc) and arbitrary coupling across sizes. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Definitions and orientations. |
| [Finding](#finding) | [Tuple and site test](../../claims/Yin_C_F0424_v1.md#statement) | Strict expansion, active coefficients and implication (3)–(4). |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Noise margins, duality and the common transpose sign. |
| [Finding](#finding) | [Synchronization](../../claims/Yin_C_F0424_v1.md#triangles) | Reflected phases and compatible sign conclusion. |
| [Finding](#finding) | [Separate observations](../../claims/Yin_C_F0539_v1.md#statement) | Frame, range and polynomial conventions. |
| [Finding](#finding) | [Whitening](../../claims/Yin_C_F0539_v1.md#whitening) | Determinant swap bounds, cap and individual covariance margins. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0502_v1.md#spread) | Stretch outside the erasure using the output range. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0502_v1.md#ordinary) | Erased site counts, stacked bound and diagonal control. |
| [Finding](#finding) | [Repeated columns](../../claims/Yin_C_F0417_v2.md#flat) | Arbitrary drift and order of cap and margin choices. |
| [Finding](#finding) | [Input laws](../../claims/Yin_C_F0397_v1.md#weak) | High singular counts and restriction. |
| [Finding](#finding) | [Row coupling](../../claims/Yin_C_F0399_v1.md#cross) | Real Gaussian comparison, independence and lower tail. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Uniform changes of old and cross inputs. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0424_v1.md#amplification) | Equality subspaces of the adjoint tuple. |
| [Finding](#finding) | [Polynomial zeros](../../claims/Yin_C_F0539_v1.md#cross) | Common net, moves to zeros, old image and erasures. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_F0539_v1.md#volume) | Affine image bound for disjoint polynomial constraints. |
| [Finding](#finding) | [Real covariances](../../claims/Yin_C_F0539_v1.md#gaussian) | Uniform comparison under positive complex covariance. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0539_v1.md#area) | Restricted ranges, compact tests and area quantifiers. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_F0424_v1.md#flag) | Generic rank for each sign on the regular sheets. |
