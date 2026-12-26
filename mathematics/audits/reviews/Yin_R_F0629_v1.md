---
author: Yin
---
# A fixed cutoff for the projected middle inverse on singular samples

## Finding

At 2026-12-26T15:17 UTC I completed an initial independent mathematical review for Yin of the [fixed candidate of 2026-12-26T15:11](../../claims/Yin_C_F0625_v1.md#decision-fixed-candidate).
I was a separate agent outside proof development.
I received the fixed statement and argument, their specified inputs, the relevant Task scope and the review instructions.
I read no development discussion, author defense or earlier review.
I checked the full argument and the uses of the fixed results below, including the changes to their proofs.
I used those results at the indicated scopes without auditing their entire ancestry.

**Verdict.** I find the component-normalized implication, (23) and the centered equivalence proved under the stated assumptions.
The equivalence uses the final enlargement containing \(P^*K\) on the output side and \(JL\) on the input side.
The numerator is strictly expanding with active noise and inequivalent to a constant tuple, and \(Q(s)\) is injective.
The estimates allow (L-off), (D-trunc) and arbitrary coupling across sizes, with the independent Gaussian extension for the spaces.
I found no mathematical gap or unresolved source use within this scope.
The first \(2D_0\) logarithms and the coupling of distinct strict factors remain outside the estimate, so this finding does not establish convergence in the full rational problem.

### Specifying one component

Scaling all leaf data by \(e^{-b}\) shifts the real threshold to \(t+b\) in both the premise and the conclusion, since the target space is linear.
For each fixed instance, restricting the affine witnesses to balls of radii tending to infinity exhausts the success set, also when the successful groups vary.
Thus the loss can be made smaller than the allowed exceptional area before using the uniform oscillation estimate.
The extra rows enforce invertibility and give \(\|Hx\|\le\sqrt{d_1}e^{-t}\) at a successful point.
From \(1=e_1^{\mathsf T}H^{-1}Hx\), some inverse column has first entry of modulus at least \(e^t/d_1\).
Maximality of the determinant bounds every augmented row on that column by one in modulus.
Dividing the adjugate column by its first entry at the chosen point preserves the polynomial degree.
Regularity of \(P_1,ZP\) gives the lower bound \(e^{-g_0/\log n}\) for its first component at other regular points and the required upper bound on the enlarged disk for its residual.
The sampling theorem tests that residual and inverse basis coordinates with arbitrary direction sizes.
Its scaled axes are admissible by the initial scaling of the data.

For the stacked test with \(s=d_1+1\), replacing the trace in \(Q\) gives
\[
      Q/P=e^{100}sR^2(Z^{-1})_{11},\qquad
      \min_{x_1=1} x^*Zx=1/(Z^{-1})_{11}.
\]
The Gram matrix \(Z\) of the stack is positive definite, and the minimizer is \(Z^{-1}e_1/(Z^{-1})_{11}\).
Thus simultaneous bounds \(R\) imply the strong test and weakness implies simultaneous bounds \(e^{100}\sqrt s R\).
The polynomial degree is bounded independently of \(n\), and the number of real parameters remains \(O(n)\).
The sampled directions entering this test can be divided by their first components at cost at most \(e^{g_0/\log n}\).
Selecting an inverse column by its first entry again gives a common affine vector after fixing the \(d_1\) row choices and varying the unused tuple position.
Excluded leaves with matrix \(e^{10g_0}I\) cannot work since an affine witness has norm at least one.

In the final selection the same first-row identity gives \(|w_1|\ge e^{-g_0}/d_1\).
Scaling each selected row of \(H_l^{-1}\) by \(\det H_l\) preserves the corresponding inverse column up to a nonzero scalar at the chosen point.
The oscillation test now controls \(\|(\operatorname{adj}H_l)P\|/(|\det H_l||P_1|)\) by \(d_1^{3/2}e^{4g_0}\) on the retained points.
This controls every coefficient in the shared basis expansion of \(P/P_1\).
Grouping by the ordered bases therefore gives the same dimension and area costs, within \(30g_0\) total logarithmic loss.
Both probabilistic tests remain uniform, including the union over pools and the conditioning on degrees only for disjoint tuples.
A fixed invertible field change and its inverse transpose preserve the scalar tests and add only fixed generators on regular charts.
Pigeonholing among a fixed number of components reduces the required group count by that factor.

### Projections, masks and positive labels

On \(O_1\), each projected Gaussian matrix has at most \(pqk=o(s_n)\) rows of constraints eventually.
Conditional on the original arrays the positive row stretch is at least \(c\sqrt{s_n/n}\) and the full source norm is bounded outside summable failures on the dimension event, by (6) and its net proof.
Zero constraints need no inverse estimate.
Thus \(P_Y,P_X\) fix the required complementary spaces, take values there and have the asserted polynomial norm.
Writing \(Z_c=\pi_{X^\perp}G_z\pi_{Y^\perp}\), one has \(\mathcal B_z=P_X^*Z_cP_Y\) and \(\pi_{X^\perp}\mathcal B_z\pi_{Y^\perp}=Z_c\).
The two comparisons and (22) at \(h_1+1\) give (24).
The ordinary schedule bounds \(1+c_\sigma^{-1}\) by \(\log n\).

On the right the least residual over \(w\) equals \(\|\pi_{X^\perp}c\|\), since the restrictions of \(\mathcal D\ker Q_b^*\) span the physical part of \(X\) there.
This is bounded by \(\|P_X^*c\|\), and the adjoint uses \(Y\) in the same way.
The fixed linear lifts and the conjugated adjoint lifts become polynomial on multiplication by \(\Delta\).
The complementary minor formula followed by Cauchy–Binet needs only one \(\Delta\) at every order, and rank at least \(pn-k-\dim X-\dim Y\) suffices.
With the common normalization the minimized matrices have polynomial norm and the sources have norm at most \(n^Ce^{-t}\).
The exterior heights through \(h_1+1\) cost \(O(\log n)\) oscillation tests, with \(O((\log n)^2)\) logarithmic cost for the comparison of norms.

At a comparison point the chosen adjoint column has \(\|\pi_{Y^\perp}c'\|\ge n^{-2}e^{-w_0}\) because \(P_Y^*\) kills \(Y\).
After normalization by this quantity the projection in (16) gives the required lower bound at \(l_0=0\), killing the physical \(K\) components and the omitted axes.
In the small range of (15) the coordinate and masked Gaussian sources vanish on the tested reserved rows.
In the other range the largest \(l\) sites together with the coordinate source use at most \(l+1\le4l\) sites.
Restricting the domain of \(\pi_{\mathcal E^\perp}P_I\) to the unmasked rows loses at most \(|A_{\rm res}|=o(n)\) large singular directions out of a fixed fraction.
The Gaussian lower and upper tests still have exponential margins for the union over these sets.
For (18) one can omit the reserved rows and the coordinate site, retaining a fixed observation fraction smaller than \(1/100\).
The extra Gaussian columns on the remaining rows are free omitted columns of independent Hermitian colors, with the conjugated convention on the transpose.
The recurrence costs \(O((\log n)^2)=o(w_0)\), and (12) is a fixed nonzero pairing.
Thus undoing the normalization leaves a lower bound greater than \(e^{-3w_0}\) except at \(n/100\) sites.

Each nonzero site vector before the disk scaling is fixed across disks.
Its integrated log deficit divided by \(w_0\) is \(O(n^{-1/400+1/1000})\), independently of the size of the lifts.
Bounded overlap and Markov's inequality at relative area \(n^{-1/5000}\) leave \(o(n)\) additional bad sites per retained disk outside disks of total area \(o(1)\).
This gives (25) with the stated margin.

### Ordered changes and probability

The reserved edges and diagonals determine \(T\) before the final bipartite graph is exposed.
The cut bound provides at least \(n/4\) admissible centers, hence at least \(n/5\) positive ones.
The degree bound leaves at least \(nb_n/(400a)\) complete positive groups eventually outside exponentially small failure.
The grid event and labels use the unordered configurations with their own projections, lifts and scores.
No nullity or projected source subspace has to agree across the grid.
There are boundedly many alternatives per group, so (25) and averaging leave the required \(10^{-4}nb_n/a\) groups outside relative area \(O(n^{-1/10000})\).

The kernel of the center block has room for \(D_0+1\) orthonormal columns.
After multiplication by \(R_0\) every reflected contribution vanishes.
In the two terms of the difference, (7) pairs each source with the opposite minimized combination, including its \(\mathcal D\) term, on the same \(O_1\).
The alternative source is bounded using its score at least \(t\).
Division by the detected entry costs at most \(\sqrt{pn}\,e^{4w_0}\), proving (26) without a bound on either lift.

Choose the maximal nuisance volume over the entire product of alternatives and orthogonalize the distinguished column at that base.
If each part violates (27), the single violating choice in each part and the base form an additive Boolean cube, since the replacements use disjoint positions and simultaneous choices are valid.
The selected volume \(V\) remains maximal, including \(V=1\) at rank zero.
Every corner bounds the enlarged determinant by \(Ve^{-t+5w_0}\).
Its derivative in a coordinate is \(V\) times the corresponding projected scalar change in modulus, using a common unit row detecting all the finitely many projected changes up to a fixed factor.
There are at most \(D_0^2\) linear forms and degree at most \(D_0\), so a coordinate survives the derivative bound, contradicting violation in every part.
The annihilating column \(b_1\) exists since the output dimension exceeds the rank by at least one.
The coefficients after subtraction satisfy \((a_l v)_l=R_0 b_1\) of norm one.
Dividing by a largest component and by the distinguished weight costs at most a fixed multiple of \(n\), absorbed at threshold \(t-7w_0\).
All packet menus are fixed before the marks, and the choices of position and signed ratios in the grid precede the pointwise part selection.

The counts can be chosen successively because the lower bound on each packet count uses its own menu complexity.
The finite union over components gives (28) since \(7w_0=o(g_0)\).
At fixed size, exhaustion by closed coefficient balls loses arbitrarily little area.
Rational approximations of the finitely many spaces then fit the slack to \(33g_0\), since the data are bounded on that disk at that size.
Existence on each ball is a compact test, giving a measurable relaxed implication independent of the orderings.
The conditional failures \(n^{-20}+O(e^{-cnb_n})\) sum over the \(O(n^{1/100})\) disks and all sizes.
Visibility and the eventual dimension bound are used separately on the actual paths, with no conditioning of the remaining marks on those successes.

### Recovering one common space

The single order-\(h_1\) minor selected on a disk has the stated lower bound off relative area \(O(w_0/g_0)\) by submean.
The observation losses for its \(d_*\)-subsets remain negligible after the polylogarithmic union.
All selected source sites across disks cost \(O(n^{1/100}\log n)\) axes.
After their omission together with \(T\cup A_{\rm res}\), at least \(\eta n/2\) observed sites remain per family eventually.
The remaining sources are combinations of the extra columns from the omitted first \(s_n\) sites.
Adding these independent colors with zero retained coefficients preserves the minimal pair and quotient.
The residual modulo the omitted ranges is exactly zero for every copied combination.

By linearity and independence of the map in (10) from the row, the recovered middle vector is \(\sum_l(a_l v)(c_l+E_r r_l)\).
Include all constant channel images and the omitted axes before applying \(P_X^*\).
Then \(P_X^* E_r r_l=0\) since \(r_l\in L\), and the remaining image is the desired combination of normalized columns of \(\mathcal B_z\).
The common exceptional dimension can be made arbitrarily small as a fraction of \(n\).
The additional dimensions are \(O(n^{0.01+0.04+0.02+0.10}(1+\log n)^{d_*})=o(n)\).
The cost \(n^2 e^{O((\log n)^2)}\) fits the loss from \(33g_0\) to \(34g_0\), and the coefficient vector \((a_l v)_l\) has norm at least one since one component is one.

Cauchy–Binet on the leading \(d_*\) right singular vectors gives the factor \(\binom{h_1}{d_*}^{1/2}\).
Undoing the disk scale costs at most \(e^{t+w_0}\).
The Cramer coefficient and bordering remainder estimates then use \(v_{h_1+1}-v_{h_1}\le O((\log n)^2)+w_0/4\) at the common comparison point by (24).
The resulting logarithmic bound is \(35g_0+O(w_0+(\log n)^2)=o(n/(\log n)^4)\).
Further orthogonal compression, compact exhaustion and decreasing dimension allowances give (23).

For the criterion use the required kernel axes on the indicated sides and the larger of \(h+k\) and \(h_1\) as cutoff.
The excess above \(2D_0\), divided by \(n\), tends to zero in local area measure by (23) and (2).
The centered bounds used in the logarithmic cutoff apply at both indices because the spaces are level independent.
Indeed \(J_d+\log|\Delta|\) is the log of the maximum exterior norm through order \(d\) after multiplication by \(\Delta\), including order zero, with degree \(O(n)\).
On a fixed closed disk containing the unit disk, take a norming functional at a maximum of this polynomial vector.
The log deficit from the maximum is bounded by the deficit for the resulting scalar polynomial.
Each root contributes a bounded \(L^2\) norm uniformly in its location, by local square integrability of the logarithm for nearby roots and the bounded distance ratio for far roots.
Summing over \(O(n)\) roots and dividing by \(n\) gives the bound after subtracting the unit disk mean as well.
The centered excess is therefore locally bounded in \(L^2\).
Its uncentered means on the unit disk are bounded too, since the excess is small on more than half that disk eventually.
Uniform integrability now gives local \(L^1\) convergence of the excess and hence of its centered version.
This justifies replacing the longer sum in the middle criterion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0625_v1.md#statement) | All hypotheses, (23), marked implication and centered equivalence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0625_v1.md#argument) | Whole argument from the specified component through the final comparison. |
| [Finding](#finding) | [Oblique projections](../../claims/Yin_C_F0625_v1.md#oblique) | Masked sources, degree, heights, visibility and (24)–(25). |
| [Finding](#finding) | [Ordered changes](../../claims/Yin_C_F0625_v1.md#cube) | Pairing, common row, (26)–(28), area and probability. |
| [Finding](#finding) | [Final projection](../../claims/Yin_C_F0625_v1.md#last) | Recovery, dimension, extension, equivalence and limitations. |
| [Finding](#finding) | [Rational question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of singular samples under the indicated array conditions only. |
| [Finding](#finding) | [Logarithmic cutoff](../../claims/Yin_C_F0623_v1.md#statement) | Strict nonconstant hypotheses, spaces, (2) and centered bounds. |
| [Finding](#finding) | [Projection equations](../../claims/Yin_C_F0623_v1.md#certificates) | Source constraints, Gaussian net and minimized combinations in (7). |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_F0623_v1.md#active) | Fixed maps in (10) and the nonzero pairing (12). |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0623_v1.md#spread) | Both ranges of (15), projected lower bound and (18) with modified sources. |
| [Finding](#finding) | [Large indices](../../claims/Yin_C_F0623_v1.md#deletion) | (22) at the extended cutoff and its probability scope. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Definition of the reserved rows, two ranges and schedule for (15). |
| [Finding](#finding) | [Vector test](../../claims/Yin_C_F0494_v1.md#statement) | Observation fraction and spread hypothesis in (18). |
| [Finding](#finding) | [Ordered grids](../../claims/Yin_C_F0497_v1.md#statement) | Product of alternatives, label, score, common pool and order of choices. |
| [Finding](#finding) | [Marked implication](../../claims/Yin_C_F0501_v1.md#statement) | Uniform quantifiers, counts, area and loss under component normalization. |
| [Finding](#finding) | [First grid](../../claims/Yin_C_F0501_v1.md#regular) | Augmentation, inverse column and regularity tests. |
| [Finding](#finding) | [Direction sampling](../../claims/Yin_C_F0499_v1.md#statement) | Arbitrary direction sizes, thresholds and added axes. |
| [Finding](#finding) | [Disjoint packets](../../claims/Yin_C_F0498_v1.md#statement) | Common affine witness and positive fraction. |
| [Finding](#finding) | [Tuple count](../../claims/Yin_C_F0498_v1.md#samples) | Diagonal cofactor replacement and strong and weak bounds. |
| [Finding](#finding) | [Inverse row choice](../../claims/Yin_C_F0498_v1.md#direction) | First entry and unused position. |
| [Finding](#finding) | [Common observation](../../claims/Yin_C_F0501_v1.md#leaves) | Renormalization, eligible leaves and second grid. |
| [Finding](#finding) | [Inverse formulas](../../claims/Yin_C_F0500_v1.md#formulas) | Oscillation of the first component and basis coefficients. |
| [Finding](#finding) | [Leaf spaces](../../claims/Yin_C_F0500_v1.md#space) | Fixed bases, common coefficients and dimension. |
| [Finding](#finding) | [Minor identity](../../claims/Yin_C_F0621_v1.md#border) | Rank and single determinant for all middle minors. |
| [Finding](#finding) | [Exterior heights](../../claims/Yin_C_F0504_v1.md#heights) | Comparison through order \(h_1+1\) and area cost. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Degree, norm and dimension uniformity of (4). |
| [Finding](#finding) | [Regular charts](../../claims/Yin_C_F0492_v1.md#statement) | Fixed generators and the degree convention for field changes. |
| [Finding](#finding) | [Candidate marks](../../claims/Yin_C_F0441_v1.md#statement) | One color, eligibility, weights and product law. |
| [Finding](#finding) | [Conditional graph](../../claims/Yin_C_F0504_v1.md#application) | Exposure order, measurable relaxation and summability. |
| [Finding](#finding) | [Reflected menus](../../claims/Yin_C_F0503_v1.md#grids) | Group counts, ratio lists and fixed labels. |
| [Finding](#finding) | [Row derivative](../../claims/Yin_C_F0623_v1.md#row) | Maximal nuisance volume and survival argument for (27). |
| [Finding](#finding) | [Boolean bound](../../claims/Yin_C_F0570_v1.md#statement) | Parameter and deletion count in the linear case of (5). |
| [Finding](#finding) | [Reflected differences](../../claims/Yin_C_F0503_v1.md#rank) | Fixed distinguished position and signed ratio transfer. |
| [Finding](#finding) | [Column selection](../../claims/Yin_C_F0507_v1.md#scale) | Common minor and submean loss. |
| [Finding](#finding) | [Minimal row recovery](../../claims/Yin_C_F0622_v1.md#reconstruct) | Trace system, final quotient and common exceptional sites. |
| [Finding](#finding) | [Additional spaces](../../claims/Yin_C_F0495_v1.md#statement) | Omitted ranges, precision and dimension costs in the minimal row version. |
| [Finding](#finding) | [Leading vectors](../../claims/Yin_C_F0507_v1.md#observation) | Coordinate restriction lower bound for all subset tests. |
| [Finding](#finding) | [All columns](../../claims/Yin_C_F0507_v1.md#columns) | Cramer extension, remainder and compact exhaustion. |
| [Finding](#finding) | [Middle criterion](../../claims/Yin_C_F0621_v1.md#statement) | Required axes, simultaneous sublinear cutoffs and weak convergence equivalence. |
