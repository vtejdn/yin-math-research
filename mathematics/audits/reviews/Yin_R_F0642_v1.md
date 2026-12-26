---
author: Yin
---

# Independent review of the signed transpose argument for the Moore–Penrose output

## Finding

At 2026-12-26T17:24 UTC I independently checked for Yin the entire [statement](../../claims/Yin_C_F0638_v1.md#statement) and [argument](../../claims/Yin_C_F0638_v1.md#argument) of the 2026-12-26T17:16 candidate.
I was a separate agent outside proof development, given the fixed candidate, its specified mathematical inputs and the review instructions.
I used those materials and necessary linked definitions and source facts, without development dialogue, author defenses or other review files.
I checked the uses of the fixed results at the scopes below, including the parts of the separated argument carried over here.
I did not re-audit the entire ancestry of those results.

**The proof establishes (2) and the stated centered and mean conclusions for both signs under the full hypotheses, with the indicator of (1).**
I found no outstanding mathematical gap.
This covers singular samples, arbitrary coupling across sizes and restriction to a deterministic subsequence.
It gives no convergence assertion under conditioning on rare events and does not settle the other denominator or numerator cases in Axis B.

### Transpose and projection identities

Deterministic site phases preserve independence, centering, absolute second moments and both truncation conditions.
They act by unitary conjugation on the pseudoinverse and the output.
For \(c=Gb\), the equations give \(c^{\mathsf T}P^*\bar k=k^*Pc=0\) for \(k\in K\).
Thus (1) removes the residual in the bilinear pairing, yielding \(G^{\mathsf T}S=\tau S^{\mathsf T}G\).
The column spaces of \(Sde^{\mathsf T}\) and its transpose agree, so \(Sd=eT\) for invertible \(T\), and cancellation of \(e,e^{\mathsf T}\) gives \(T^{\mathsf T}=\tau\sigma T\).
For a block diagonal channel change, unitarity of \(S_2\) gives \(\ker((S_2Q)^*)=S_2 L_0\) as required.

Applying \(S\) and its inverse to the second subspace identity gives both inclusions of the spans of the individual site columns.
After restriction and taking all channel copies, \(X_1=\overline{Y_1}\) and this space is invariant under every channel map.
Both \(P_X^*\) and \(P_Y^{\mathsf T}\) have kernel \(X_1\).
Each projection therefore changes a vector by an element killed by the other even after applying \(S^{\mathsf T}\) or \(S^{-\mathsf T}\).
This proves both comparisons in (4) without identifying the two oblique projections.
For the source \(E_i\) the input auxiliary system has zero right side, the border acts by zero and the output correction still gives \(P_X^*\).
Consequently (5) follows from the same pairing, and
\[
 T^{\mathsf T}R_i Z E_j=\tau (R_j Z E_i)^{\mathsf T}T
\]
gives precisely (6).
All these identities use ordinary transpose in the chosen basis.

### Uniform comparison for the selected columns

For \(\tau=-1\), alternation sends a leading singular pair \(v,u\) to \(\bar u,-\bar v\) at the same singular value, with \(v^*\bar u=0\).
The two factorizations in (4) then bound \(s_l(\mathcal B)\) from below by \(n^{-C}\|\mathcal B\|\) in decreasing order, also for \(l=1\).
The generic rank of \(G\) loses only \(o(n)\) further dimensions under the masks and projections.
Given the previous data, the projection of \(F\) on the first \(l\) right directions is square Gaussian.
The determinant and cofactor height tests reduce the small singular value exception for this Gaussian to threshold \(n^C e^{-w}\), with summable probability after integration.

For (8) the right trace argument uses just the one orientation.
For the first row \(\rho\) of \(e^{\mathsf T}\) choose the middle component of the lift \(v\) so that \(\rho(v)\ne0\), extending \(\rho\) by zero.
The quotient recovers \(c+E_r r_0\) up to this factor, where \(r_0\in L_0\) and \(P_X^* I^*\) kills its channel image.
It also recovers every row of \(e^{\mathsf T}c\) by (3) of the relative pivot argument, since the substituted drive has zero first block and independent middle columns.
Thus for input \(Fu\) the quotient norm on \(O\) dominates \(n^{-C}\|D_{\rm all}u\|\).
The projected sources lie in the same masked spans enlarged by \(l\) Gaussian columns.
These vanish on the reserved rows, cost \(o(n)\) directions in the second range and can be supplied by independent omitted columns in the upper test.
The recurrence from zero loses only \(e^{O((\log n)^2)}\).
Failure on \(n/100\) sites would bound the squared tail by \(Cn e^{-4(\log n)^3}\|D_{\rm all}u\|^2\) by the upper test on a smaller fixed fraction.
This contradicts the recurrence whenever the norm is positive.
Both estimates are uniform implications for the whole source span, so the exceptional sites may vary with \(u\).

In the normalized columns a first row \((a,b)\) of length \(h>0\) has unit null direction \((-b,a)^{\mathsf T}/h\).
The second row evaluated there has modulus equal to the absolute two-row determinant divided by \(h\).
Applying (8) separately to the two directions thus gives (9) by Cauchy–Binet, with the one-column case immediate.
The integrated deficit per polynomial vector is \(O(n^{1-1/400})=o(w)\), also after averaging over lists.
Submean on the disk of twice the radius about \(z_*\) costs \(O(w/g_1)\) relative area.
Replacing rows of a largest minor on \(H\) then bounds every coefficient by \(C_r e^{g_1/500}\), sufficient for the second inequality of (7) even after summing over rows.
The product of singular values of \(\Delta\mathcal B F\) there is at least \(e^{lv_1-g_1/100}\).
Dividing out at most \(l-1\) factors bounded by \(n^C e^{v_1}\), then \(|\Delta|\le e^{v_0}\), proves the first inequality of (7) by the second, for either sign of \(t\).

### Exposure and common constraints

Both candidates obey the marked entry restriction since their laws are absolutely continuous with respect to the original law.
The cut marks leave \(Q\), the kernel spaces, the masks and the probe maps fixed.
The cut estimate excludes the stated deficient center sets since \(0.4(0.11)>1/40\) for a primary interval and \(0.4(0.23)>1/20\) for the secondary interval.
Before imposing success the retained rows are independent, giving the stated degree exceptions by binomial tails and a union over sets of rows.
After the four site losses, even for two rows the list fraction is at least \(0.08^2-10^{-4}>10^{-3}\).
This permits fixing \(H\) by averaging without a simultaneous exceptional set for all directions.

Given the degrees and ordered tails at these disjoint rows, the remaining injections are independent of each other and of the exterior before the success test.
The partition event has the same positive probability for each tuple of injections, and success ignores order inside each group.
The box lower bound \(n^{-9\cdot 2^{m'}}\) dominates \(m'n^{-k/3}\).
Distinct strings in disjoint groups still give disjoint nonempty changes within each row.
The whole increment has rank at most \(2lr\).
Grouping at that rank uses the full cofactor list, so only finitely many string and base choices need be fixed, irrespective of which entry maximizes the list.
The base determinant lower bound and both corner height comparisons give (10) with polynomial probe costs.

For each primary row the drive \(d\) has full column rank on the middle, and the homogeneous auxiliary equations leave only the ordinary omitted ranges on restricting the solution.
Disjoint supports give scalar least stretch \(1/(3n)\) or larger.
The single-orientation prescription costs \(D_0r\) dimensions per row before restrictions and gives all square responses after \(e^{\mathsf T}\).
Restricting the common forms to one row at a time and adding solutions respects all the forms.
The counts allow the extra \(x\) row and, separately, every allowed \(y\) deletion pattern.
The \(y\) forms use only the individual member and fixed primary data, so its label is available before comparing alternatives.
The packet and uniform coordinate exceptions together have smaller probability than the retained secondary event.
The count \(n b_n/(600 k_2)\) exceeds \(4\theta n b_n\), and the signed ratios belong to the polynomial menus fixed before secondary marking.

### Cancellation and passage to the limit

The reverse weights are \(\sigma\) times the forward weights before complex-linear extension.
By (6) this gives \(U_i=T^{-1}V_i^{\mathsf T}T_H\) and \(Tc=a^{\mathsf T}T_H\) in (11).
Since \(U_i^{\mathsf T}T=T_HV_i\), the two matching equations give exactly (12), including the repeated column for \(l=1\).
From (7), \(D_iD_H^\dagger\) has operator norm at most \(e^{g_1/100}\) by testing \(u=D_H^\dagger v\), and rank at most \(l\).
The extra row constraint thus gives (13) for each row before counting exceptions, without adding that row to the kernel list.
Clearing the fixed rational factors in the common equations retains degree \(O(n)\).

The second summand after substitution in the mixed estimate contributes
\[
 \tau\sigma W_{2,j}^{\mathsf T}T c\,\delta_{1,H}
 =\tau\sigma\delta_{1,H}^{\mathsf T}T_H^{\mathsf T}aW_{2,j}
 =\delta_{1,H}^{\mathsf T}T_H aW_{2,j}.
\]
The first has the factor \(\tau\).
Thus the half row in (15) adds two equal contributions for \(\tau=1\), while the negative second row for \(\tau=-1\) kills the second contribution and reverses the sign of the first.
The target cost \(Ce^{-t+2g_1}\) follows from (7) and bounded \(T_H^{-1}\).
Including the prescription cost and the mixed bound gives \(C'e^{7.01g_1}\le e^{8g_1}\) for \(\|\xi\|\le1\).
Subtraction and division cost at most \(6n\), leaving the threshold \(-9g_1\) with common denominator \(\Delta^2\).
Markov's inequality leaves at least half the pairs outside the stated loss, and the coordinate estimate gives error \(e^{19g_1}\) within the disk allowances.

Integrating the joint \(n^{-6}\) bound over the bounded-overlap grid is summable.
Goodness and the eventual site tests are needed only on the realized samples with (1).
The \(2D_0\) independent first probes retain the original Gaussian law given the initial projected operator.
Scalar reconstruction costs \(O(D_0 n^{0.01+0.03+0.02+0.10})\) dimensions beyond the common allowance and gives the claimed \(e^{21g_1}\) error.
The Gaussian estimate holds for every further projection, including the one obtained from those probes.
After the leading \(2D_0\) terms, the fixed cutoff costs \(O(n/(\log n)^3)\) up to logarithmic order and the remaining normalized sum vanishes by the logarithmic cutoff.
Countable exhaustion gives level-independent spaces of dimension \(o(n)\) after the final kernel enlargements.
The middle comparison and centered exponential bounds apply pathwise along the indicated sizes.
Dividing \(\log|\det(R-z)|\) by \(mn\) yields the normalized potential.
The weak assertion descends to the original arrays, and the uniformly bounded centered disk norms give the claimed moments by bounded convergence, without division by the probability of (1).

### Source scope

I checked the direct project inputs at their uses.
The candidate names real quantifier elimination at (8) without a source link.
The applicable locator is [Coste, October 2002, Theorem 2.6, printed p. 28](../literature/Cos00/readme.md#ordered-real-field).
I accept the recorded statement for the finite polynomial inequalities with real and imaginary parts as variables and the thresholds as real parameters, without re-auditing the source proof.
For (8) alone a strict failure on a fixed list also persists for a nearby vector with rational real and imaginary parts.
The locator can be attached at the existing invocation without changing the mathematics.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0638_v1.md#statement) | All hypotheses, both signs, indicator, normalizations, coupling, subsequences, weak, centered and mean conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0638_v1.md#argument) | Whole proof from the constrained pairing and oblique projections through the final transfer. |
| [Finding](#finding) | [Column comparison](../../claims/Yin_C_F0638_v1.md#sites) | Singular pair, simultaneous directions, site selection, minors and area estimates (7)–(9). |
| [Finding](#finding) | [Cube](../../claims/Yin_C_F0638_v1.md#cube) | Exposure, joint primary rows, grouping and corner bounds. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0638_v1.md#directions) | One-orientation responses, common forms, positive alternatives and menus. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0638_v1.md#recovery) | Matching, transpose signs, target cost, subtraction and prescribed coordinate. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0638_v1.md#assembly) | Summability, projections, cutoffs and pathwise passage. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose evaluation and normalization only. |
| [Finding](#finding) | [Strict input](../../claims/Yin_C_F0623_v1.md#statement) | Array and numerator hypotheses and logarithmic cutoff. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_F0623_v1.md#active) | Middle image (10) and the amplified trace action. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0623_v1.md#spread) | Recurrence (15) and upper test (18) for the right source span. |
| [Finding](#finding) | [Separated statement](../../claims/Yin_C_F0637_v1.md#statement) | Comparison only, with no separation assumption imported. |
| [Finding](#finding) | [Constrained inverse](../../claims/Yin_C_F0621_v1.md#border) | Middle equations and vanishing border. |
| [Finding](#finding) | [Square system](../../claims/Yin_C_F0624_v1.md#pencil) | Physical columns, projections, Gaussian distance bound and polynomial degree. |
| [Finding](#finding) | [Masks and probes](../../claims/Yin_C_F0633_v1.md#probes) | Available sites, grid, dimensions and fresh Gaussian columns. |
| [Finding](#finding) | [Mixed derivative](../../claims/Yin_C_F0636_v1.md#statement) | Padded widths, common restrictions, matching and estimate (2). |
| [Finding](#finding) | [Polynomial list](../../claims/Yin_C_F0636_v1.md#choices) | Clearing denominators with the rational row multiplier. |
| [Finding](#finding) | [Disk test](../../claims/Yin_C_F0637_v1.md#heights) | Measurability and joint failure formulation. |
| [Finding](#finding) | [Relative pivot](../../claims/Yin_C_F0637_v1.md#relative) | One-sided trace argument and all right observed rows. |
| [Finding](#finding) | [Gaussian slots](../../claims/Yin_C_F0631_v1.md#gaussian) | Masked source extension and available sites alone. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Degree and integrated deficit of polynomial vectors. |
| [Finding](#finding) | [Candidates](../../claims/Yin_C_F0441_v1.md#statement) | Single color, eligible cuts, weights and product marking. |
| [Finding](#finding) | [Exposure and heights](../../claims/Yin_C_F0633_v1.md#primary) | Order of exposure and two height comparisons. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0624_v1.md#selection) | Combined rank and full coordinate lists. |
| [Finding](#finding) | [One-site counts](../../claims/Yin_C_F0637_v1.md#cube) | Retained product and positive secondary alternatives. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Joint lower bound with common exterior. |
| [Finding](#finding) | [Partitions](../../claims/Yin_C_F0442_v1.md#proof) | Uniform injections and independent subset choices. |
| [Finding](#finding) | [Prescription](../../claims/Yin_C_F0626_v1.md#statement) | Middle drives, site exceptions, constraints, deletions and precision. |
| [Finding](#finding) | [Packets](../../claims/Yin_C_F0497_v1.md#statement) | One part and packet, preserved label and common pool. |
| [Finding](#finding) | [Coordinate estimate](../../claims/Yin_C_F0635_v1.md#statement) | Both tests, finite menus and fixed observation data. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0637_v1.md#assembly) | Integration and exhaustion adapted to the indicator. |
| [Finding](#finding) | [Reconstruction](../../claims/Yin_C_F0622_v1.md#reconstruct) | Scalar trace, omitted sources and additional dimensions. |
| [Finding](#finding) | [Gaussian estimate](../../claims/Yin_C_F0633_v1.md#sketch) | Pre-probe operator and arbitrary final projection. |
| [Finding](#finding) | [Fixed cutoff](../../claims/Yin_C_F0625_v1.md#statement) | Bound (23) before the last kernel enlargements. |
| [Finding](#finding) | [Middle comparison](../../claims/Yin_C_F0621_v1.md#statement) | Level-independent compressions and pathwise criterion (3). |
| [Finding](#finding) | [Area criterion](../../claims/Yin_C_F0506_v1.md#limit) | Normalized sum and local powers. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0510_v1.md#centering) | Uniform disk norms, weak convergence and bounded convergence. |
| [Finding](#finding) | [Coste, Theorem 2.6](../literature/Cos00/readme.md#ordered-real-field) | Recorded source statement for measurability of (8). |
